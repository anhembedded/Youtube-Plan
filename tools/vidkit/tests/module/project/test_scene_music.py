import dataclasses
import tempfile
import unittest
from pathlib import Path

from tests.module.project.test_video_builder import FakeLevels, builder, make_project, scenes_file
from vidkit.core import VidkitError


class TestSceneMusicAndLoopedEffects(unittest.TestCase):
    """The test project: SC-1 says 0 to 4 s, SC-2 4 to 8 s of the voice; voice mean -20 dB; every music file mean -17 dB, so a bed 28 dB under the voice is -31 dB."""

    def build(self, scene_music=None, sfx=None, music_dir=True, files=("BGM-09_tense.mp3", "BGM-11_end.mp3")):
        with tempfile.TemporaryDirectory() as tmp:
            data = scenes_file()
            data["sound_levels"] = {"SFX-01": [-12, -30]}
            for scene, spec in zip(data["scenes"], scene_music or [None, None]):
                if spec is not None:
                    scene["music"] = spec
            if sfx is not None:
                data["scenes"][0]["sfx"] = [sfx]
            project = make_project(Path(tmp), data)
            folder = Path(tmp) / "music"
            folder.mkdir()
            for f in files:
                (folder / f).write_bytes(b"x")
            if music_dir:
                project = dataclasses.replace(project, music_dir=folder)
            b = builder()
            b._meter = FakeLevels({"v.mp3": -20.0, "BGM-09_tense.mp3": -17.0, "BGM-11_end.mp3": -17.0})
            return b.build(project).cues[1:]

    def music(self, *a, **kw):
        return [c for c in self.build(*a, **kw) if c.path.name.startswith("BGM")]

    def test_each_scene_has_its_own_music_that_fades_into_the_next(self):
        """VK-64: `music` of a scene plays the file `BGM-nn_*.mp3` of `music_dir` from the start of the scene to its end plus the fade out (so it fades while the next scene's music
        fades in; the last scene of the video ends at the end of the scene so its fade out is inside the video), 28 dB under the voice by default, `below_db` moves it, and a scene with no `music` or with `false` has none."""
        cues = self.music([{"id": "BGM-09", "fade": [0.5, 1.0]}, {"id": "BGM-11", "below_db": 27.0}])
        got = [(c.path.name, c.start, c.seconds, c.fade_in, c.fade_out, c.gain_db, c.loop) for c in cues]
        self.assertEqual(got, [("BGM-09_tense.mp3", 0.0, 5.0, 0.5, 1.0, -31.0, True), ("BGM-11_end.mp3", 4.0, 5.0, 1.5, 1.5, -30.0, True)])
        self.assertEqual(self.music([False, None]), [])

    def test_a_scene_may_list_several_tracks_one_after_another(self):
        """VK-64: `music` as a list gives one cue for each entry, each with its own `from`, `until` and file."""
        cues = self.music([[{"id": "BGM-09", "from": 0.0, "until": 2.0, "fade": 0.5}, {"id": "BGM-11", "from": 2.0, "until": "end", "fade": 0.5}], None])
        self.assertEqual([(c.path.name, c.start, c.seconds) for c in cues], [("BGM-09_tense.mp3", 0.0, 2.5), ("BGM-11_end.mp3", 2.0, 2.5)])

    def test_tracks_of_a_list_that_overlap_are_an_error(self):
        """VK-64 (independent review, 2026-11-15): an entry that starts before the one before it ends is an error that names the scene and says to move `from`."""
        with self.assertRaises(VidkitError) as caught:
            self.build([[{"id": "BGM-09", "from": 0.0, "until": 3.0}, {"id": "BGM-11", "from": 2.0, "until": "end"}], None])
        self.assertIn("overlap", str(caught.exception))

    def test_the_music_of_a_scene_may_start_late_and_end_early(self):
        """VK-64: `from` and `until` are moments of the scene like `at` (seconds, a spoken phrase, `end`)."""
        cues = self.music([{"id": "BGM-09", "from": 1.0, "until": 3.0, "fade": 0.5}, None])
        self.assertEqual([(c.start, c.seconds) for c in cues], [(1.0, 2.5)])

    def test_missing_music_folder_unknown_file_or_bad_times_are_errors_that_name_the_scene(self):
        """VK-64, VK-42: a scene that names music with no `music_dir`, an ID with no file, a level outside the niche's range or an `until` before `from` stops the build and names the scene."""
        cases = [({"music_dir": False, "scene_music": [{"id": "BGM-09"}, None]}, "music_dir"), ({"scene_music": [{"id": "BGM-77"}, None]}, "BGM-77"),
                 ({"scene_music": [{"id": "BGM-09", "below_db": 10}, None]}, "26"), ({"scene_music": [{"id": "BGM-09", "from": 3.0, "until": 1.0}, None]}, "later than")]
        for kw, word in cases:
            with self.subTest(word):
                with self.assertRaises(VidkitError) as caught:
                    self.build(**kw)
                self.assertIn(word, str(caught.exception))

    def test_an_effect_can_loop_to_fill_a_time_with_fades(self):
        """VK-64 (owner, 2026-11-15: ambience of 12 to 20 s played once and left a silent stretch): an effect with `loop`, `until` and `fade` is one cue that repeats its file from `at`
        to the moment `until` (2 s from the start of the scene to its end at 4 s makes 2 s), fading in and out inside it; with `seconds` it plays that long; with neither it plays to its end."""
        loop = self.build(sfx={"id": "SFX-01", "at": 2.0, "until": "end", "loop": True, "fade": [0.5, 1.0]})[0]
        self.assertEqual((loop.start, loop.seconds, loop.loop, loop.fade_in, loop.fade_out), (2.0, 2.0, True, 0.5, 1.0))
        fixed = self.build(sfx={"id": "SFX-01", "at": 1.0, "seconds": 3.0, "loop": True})[0]
        self.assertEqual((fixed.start, fixed.seconds, fixed.fade_out), (1.0, 3.0, 0.0))
        plain = self.build(sfx={"id": "SFX-01", "at": 1.0})[0]
        self.assertEqual((plain.seconds, plain.loop, plain.fade_in, plain.fade_out), (None, False, 0.0, 0.0))

    def test_an_effect_that_would_play_for_no_time_or_fade_longer_than_itself_is_an_error(self):
        """VK-64, VK-42: `until` at or before `at`, or fades longer than the time, stops the build with a message that names the sound and the scene."""
        for sfx in ({"id": "SFX-01", "at": 3.0, "until": 1.0}, {"id": "SFX-01", "at": 1.0, "seconds": 1.0, "fade": 2.0}):
            with self.subTest(sfx):
                with self.assertRaises(VidkitError) as caught:
                    self.build(sfx=sfx)
                self.assertIn("SFX-01", str(caught.exception))


    def test_seconds_wins_over_until_and_a_fade_without_a_time_is_an_error(self):
        """VK-64 (independent review, 2026-11-15: no test set both): an effect with `seconds` and `until` plays for `seconds`; a `fade` with neither is an error that says what to add."""
        both = self.build(sfx={"id": "SFX-01", "at": 1.0, "seconds": 1.0, "until": "end", "loop": True})[0]
        self.assertEqual(both.seconds, 1.0)
        with self.assertRaises(VidkitError) as caught:
            self.build(sfx={"id": "SFX-01", "at": 1.0, "fade": 1.0})
        self.assertIn("until", str(caught.exception))

    def test_a_project_with_music_and_no_effects_needs_no_sound_levels(self):
        """VK-64: a scene file with `music` and no `sfx` or `sound_levels` builds."""
        with tempfile.TemporaryDirectory() as tmp:
            data = scenes_file()
            data.pop("sound_levels")
            for scene in data["scenes"]:
                scene.pop("sfx", None)
            data["scenes"][0]["music"] = {"id": "BGM-09"}
            project = make_project(Path(tmp), data)
            folder = Path(tmp) / "music"
            folder.mkdir()
            (folder / "BGM-09_tense.mp3").write_bytes(b"x")
            b = builder()
            b._meter = FakeLevels({"v.mp3": -20.0, "BGM-09_tense.mp3": -17.0})
            self.assertEqual(len(b.build(dataclasses.replace(project, music_dir=folder)).cues), 2)


if __name__ == "__main__":
    unittest.main()
