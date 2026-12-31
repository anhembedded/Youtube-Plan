import json
import tempfile
import unittest
from pathlib import Path

from vidkit.audio import CharShareCaptionSplitter
from vidkit.core import SoundMixer, VidkitError
from vidkit.project import JsonProjectLoader
from vidkit.project.impl.hashed_voice_joiner import HashedVoiceJoiner
from vidkit.project.impl.splitter_caption_planner import SplitterCaptionPlanner


class RecordingMixer(SoundMixer):
    def __init__(self):
        self.calls = []

    def mix(self, cues, seconds, out, loudness=None):
        self.calls.append((list(cues), seconds, loudness))
        Path(out).write_bytes(b"wav")
        return Path(out)


def lines(tmp: Path):
    files = [tmp / "a.wav", tmp / "b.wav"]
    for k, f in enumerate(files):
        f.write_bytes(bytes([k]) * 10)
    return [(files[0], 0.2, 1.2, 0.0), (files[1], 2.0, 1.5, -3.0)]


class TestVoiceTrack(unittest.TestCase):
    def test_vk167_voice_track_joins_lines_at_their_start(self):
        """VK-167, D-212: every line goes on the track at its `start`, cut to its seconds and with its own gain, the track is `seconds` long and is not normalised (no loudness is given to the mixer)."""
        with tempfile.TemporaryDirectory() as tmp:
            mixer, out = RecordingMixer(), Path(tmp) / "build" / "voice.wav"
            HashedVoiceJoiner(mixer).join(lines(Path(tmp)), 6.0, out)
            cues, seconds, loudness = mixer.calls[0]
        self.assertEqual([(c.start, c.gain_db, c.clip) for c in cues], [(0.2, 0.0, (0.0, 1.2)), (2.0, -3.0, (0.0, 1.5))])
        self.assertEqual((seconds, loudness), (6.0, None))

    def test_vk167_voice_track_is_kept_while_its_lines_do_not_change(self):
        """VK-167: the track is stored with the hash of the line files, seconds and levels: the same lines mix once; a changed file, start or length mixes again."""
        with tempfile.TemporaryDirectory() as tmp:
            mixer, out, found = RecordingMixer(), Path(tmp) / "voice.wav", lines(Path(tmp))
            joiner = HashedVoiceJoiner(mixer)
            joiner.join(found, 6.0, out)
            joiner.join(found, 6.0, out)
            self.assertEqual(len(mixer.calls), 1)
            found[0][0].write_bytes(b"changed")
            joiner.join(found, 6.0, out)
            joiner.join([(found[0][0], 0.3, 1.2, 0.0), found[1]], 6.0, out)
            joiner.join([(found[0][0], 0.3, 1.2, 0.0), found[1]], 7.0, out)
            self.assertEqual(len(mixer.calls), 4)

    def test_vk167_missing_voice_file_is_an_error_with_a_fix(self):
        """VK-167, VK-42: a line whose file does not exist is a VidkitError that names the file and says how to fix it."""
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(VidkitError) as cm:
                HashedVoiceJoiner(RecordingMixer()).join([(Path(tmp) / "none.wav", 0.0, 1.0, 0.0)], 2.0, Path(tmp) / "v.wav")
        self.assertIn("none.wav", str(cm.exception))
        self.assertTrue(cm.exception.fix)

    def test_voice_joiner_progress_corrupt_hash_empty_out_and_backend_switch(self):
        from unittest import mock

        class ProgressStub(SoundMixer):
            def __init__(self, version="1"):
                self.version = version
                self.calls = 0

            def mix(self, cues, seconds, out, loudness=None):
                raise AssertionError("should call mix_with_progress")

            def mix_with_progress(self, cues, seconds, out, loudness=None, on_progress=None, on_warn=None):
                self.calls += 1
                if on_progress is not None:
                    on_progress(1.0, seconds, "1.0/6.0 s")
                Path(out).write_bytes(b"wav")
                return Path(out)

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            found, out, rep = lines(root), root / "voice.wav", mock.Mock()
            m1 = ProgressStub("v1")
            j1 = HashedVoiceJoiner(m1, reporter=rep)
            j1.join(found, 6.0, out)
            j1.join(found, 6.0, out)
            self.assertEqual(m1.calls, 1)
            rep.progress.assert_any_call("voice join", 1.0, 6.0, "1.0/6.0 s")
            out.write_bytes(b"")  # empty file must not count as cache hit
            j1.join(found, 6.0, out)
            self.assertEqual(m1.calls, 2)
            out.with_suffix(".hash").write_bytes(b"\xff\xfe")  # corrupt UTF-8
            j1.join(found, 6.0, out)
            self.assertEqual(m1.calls, 3)
            m2 = ProgressStub("v2")  # different backend version invalidates cache
            HashedVoiceJoiner(m2, reporter=rep).join(found, 6.0, out)
            self.assertEqual(m2.calls, 1)


class TestCaptions(unittest.TestCase):
    def test_vk167_subtitles_come_from_line_text(self):
        """VK-167, D-212: each line's text is split into captions inside the line's own seconds (same splitter as a script): no caption crosses into the next line, every word is kept once,
        and a line with no text gives none."""
        text = "Look at the rim of this bronze disc, and count the notches around it twice."
        cues = SplitterCaptionPlanner(CharShareCaptionSplitter(30, 12, 0.8, 50)).cues([(2.0, 8.0, "Which one would you keep?"), (0.0, 1.9, text)])
        self.assertEqual([round(c.start, 3) for c in cues][0], 0.0)
        first = [c for c in cues if c.end <= 1.9 + 1e-6]
        self.assertGreaterEqual(len(first), 2)
        self.assertEqual(" ".join(c.text for c in first).split(), text.split())
        self.assertEqual(min(c.start for c in cues if c.start >= 1.9), 2.0)
        self.assertAlmostEqual(max(c.end for c in cues), 8.0, places=3)
        self.assertEqual(SplitterCaptionPlanner(CharShareCaptionSplitter()).cues([]), [])


class TestTimelineLoader(unittest.TestCase):
    def project(self, tmp: Path, inputs: dict) -> Path:
        folder = tmp / "produce" / "VP-001_t"
        folder.mkdir(parents=True)
        (folder / "project.json").write_text(json.dumps({"id": "VP-001", "name": "t", "niche": "N", "lang": "en", "composition": {"width": 90, "height": 160, "fps": 10}, "inputs": inputs,
                                                         "output": "build"}), encoding="utf-8")
        return folder

    def test_vk168_timeline_requires_register(self):
        """VK-168, VK-20: a project with `inputs.timeline` needs `inputs.register` and says so with a fix; it needs no script, voice or subtitles, and its voice and subtitles are files under `build/`."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            base = {"timeline": "timeline.json", "images": "images", "sounds": "sounds"}
            with self.assertRaises(VidkitError) as cm:
                JsonProjectLoader(tmp).load(self.project(tmp, base))
            self.assertIn("register", cm.exception.fix)
            (tmp / "produce" / "VP-001_t" / "project.json").write_text(json.dumps({"id": "VP-001", "name": "t", "niche": "N", "lang": "en", "composition": {"width": 90, "height": 160, "fps": 10},
                                                                                   "inputs": {**base, "register": "script.md"}, "output": "build"}), encoding="utf-8")
            loaded = JsonProjectLoader(tmp).load(tmp / "produce" / "VP-001_t")
        self.assertTrue(loaded.timeline)
        self.assertEqual((loaded.script.name, loaded.voice.parts[-2:], loaded.subtitles.parts[-2:]), ("timeline.json", ("build", "timeline_voice.wav"), ("build", "timeline_subtitles.srt")))
        self.assertEqual(loaded.register.name, "script.md")

    def test_vk168_old_project_is_not_a_timeline_project(self):
        """VK-168: a project with script, voice and subtitles loads as before and is not a timeline project."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            folder = self.project(tmp, {"script": "s.md", "voice": "v.mp3", "subtitles": "s.srt", "images": "images", "sounds": "sounds"})
            self.assertFalse(JsonProjectLoader(tmp).load(folder).timeline)


if __name__ == "__main__":
    unittest.main()


class TestSoundByPath(unittest.TestCase):
    def test_vk167_a_sound_may_be_a_file_path_from_the_timeline(self):
        """VK-167, EPIC-041E: a `sound` that ends in `.mp3` is a file written from the timeline file; a missing one is not found, and a shared `SFX-nn_` file needs no register row but a bed does."""
        from vidkit.project.impl.timeline_assets import sound_file, unregistered
        from vidkit.timeline import EditClip, EditTimeline, EditTrack
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "a" / "b"
            (base / "snd").mkdir(parents=True)
            (base / "snd" / "SFX-01_x_take2.mp3").write_bytes(b"x")
            (base / "snd" / "BGM-01_y.mp3").write_bytes(b"x")
            project = JsonProjectLoader  # only the class is needed: sound_file reads no field for a path
            self.assertEqual(sound_file("snd/SFX-01_x_take2.mp3", project, base), (base / "snd" / "SFX-01_x_take2.mp3").resolve())
            self.assertIsNone(sound_file("snd/none.mp3", project, base))
            clips = (EditClip("F", "sfx", sound="snd/SFX-01_x_take2.mp3", start=0.0), EditClip("M", "bgm", sound="snd/BGM-01_y.mp3", start=0.0))
            spec = EditTimeline("timeline/1", (), (), (), None, (EditTrack("v", "video", (EditClip("A", "video", duration=1.0),)), EditTrack("s", "sfx", clips[:1]), EditTrack("m", "bgm", clips[1:])))
            self.assertEqual(unregistered(spec, base, set(), set()), ["snd/BGM-01_y.mp3"])
            self.assertEqual(unregistered(spec, base, {(base / "snd" / "BGM-01_y.mp3").resolve()}, set()), [])


class TestSoundLevelWithoutMean(unittest.TestCase):
    def test_regression_sound_level_list_of_one_value(self):
        """VK-167, EPIC-041E (2026-12-04): a timeline writes `sound_levels` as `[offset]`; the reader takes it and leaves the file mean to the meter instead of failing with an index error."""
        from vidkit.project.impl.scene_file_reader import SceneFileReader
        out = SceneFileReader()._parse_sound_levels({"SFX-01": [-12.0], "SFX-02": [-10.0, -30.0], "SFX-03": -8}, "t.json", [])
        self.assertEqual((out["SFX-01"].offset_db, out["SFX-01"].file_mean_db, out["SFX-02"].file_mean_db, out["SFX-03"].offset_db), (-12.0, None, -30.0, -8.0))


class TestSoundPlacement(unittest.TestCase):
    SPANS = (("SC-A", 0.0, 3.0), ("SC-B", 3.0, 6.0))

    def data(self, sounds):
        from vidkit.project.impl.timeline_scene_data import scene_data
        from vidkit.timeline import CompiledEdit, EditClip, EditTimeline, EditTrack
        spec = EditTimeline("timeline/1", (), (), (), None, (EditTrack("v", "video", (EditClip("A", "video", duration=1.0),)),))
        compiled = CompiledEdit(({"name": "SC-A"}, {"name": "SC-B"}), ((), ()), self.SPANS, (), tuple(sounds), (), 6.0, ())
        return scene_data(spec, compiled, {}, Path("."), Path("."))

    def test_vk167_an_effect_on_a_scene_boundary_goes_to_the_later_scene(self):
        """VK-167: an effect that starts exactly where a scene starts is written in that (later) scene, with `at` 0, and its gain goes to `sound_levels`."""
        data = self.data([("SFX-01", 3.0, 1.0, "sfx", -12.0, 0.0, 0.0, False)])
        self.assertNotIn("sfx", data["scenes"][0])
        self.assertEqual((data["scenes"][1]["sfx"][0]["at"], data["sound_levels"]), (0.0, {"SFX-01": [-12.0]}))

    def test_vk167_a_bed_over_two_scenes_ends_in_the_scene_where_it_stops(self):
        """VK-167: a bed that starts in the first scene and stops in the second is a `music` entry of the first, with `until` naming the second scene and the second in it."""
        music = self.data([("BGM-01", 1.0, 4.0, "bgm", -22.0, 0.5, 1.0, True)])["scenes"][0]["music"][0]
        self.assertEqual((music["from"], music["until"], music["below_db"]), (1.0, {"scene": "SC-B", "at": 2.0}, -22.0))

    def test_vk167_one_effect_with_two_gains_is_refused(self):
        """VK-167, VK-42: the same effect at two levels is an error that names the scene and says how to fix it."""
        with self.assertRaises(VidkitError) as cm:
            self.data([("SFX-01", 1.0, 1.0, "sfx", -12.0, 0.0, 0.0, False), ("SFX-01", 4.0, 1.0, "sfx", -9.0, 0.0, 0.0, False)])
        self.assertIn("SC-B", str(cm.exception))
        self.assertTrue(cm.exception.fix)


class TestFailedMixAndCaptions(unittest.TestCase):
    def test_regression_a_failed_voice_mix_leaves_no_stamp(self):
        """VK-167, independent review of EPIC-041 B..E (2026-12-04): a mix that raises must remove the old `.hash`, so the partial track is never taken for a good one."""
        class Failing(RecordingMixer):
            def mix(self, cues, seconds, out, loudness=None):
                Path(out).write_bytes(b"partial")
                raise RuntimeError("disk full")
        with tempfile.TemporaryDirectory() as tmp:
            out, found = Path(tmp) / "voice.wav", lines(Path(tmp))
            HashedVoiceJoiner(RecordingMixer()).join(found, 6.0, out)
            found[0][0].write_bytes(b"changed")
            with self.assertRaises(RuntimeError):
                HashedVoiceJoiner(Failing()).join(found, 6.0, out)
            self.assertFalse(out.with_suffix(".hash").exists())
            mixer = RecordingMixer()
            HashedVoiceJoiner(mixer).join(found, 6.0, out)
            self.assertEqual(len(mixer.calls), 1)


class TestSoundIds(unittest.TestCase):
    def test_regression_a_sound_by_path_keeps_its_lint_id(self):
        """VK-167, independent review of EPIC-041 B..E (2026-12-04): a sound named by an `.mp3` path answers to its `SFX-nn` prefix in the lints, and `video-sound` matches its cue by file (any case of `.mp3`)."""
        from vidkit.project.impl.sound_ids import logical_id, names_cue
        self.assertEqual((logical_id("/a/SFX-12_door_take2.MP3"), logical_id("SFX-12")), ("SFX-12", "SFX-12"))
        self.assertTrue(names_cue("/a/SFX-12_door.mp3", Path("/a/SFX-12_door.mp3")))
        self.assertFalse(names_cue("/a/SFX-12_door.mp3", Path("/b/SFX-12_door.mp3")))
        self.assertTrue(names_cue("SFX-12", Path("/b/SFX-12_door.mp3")))
