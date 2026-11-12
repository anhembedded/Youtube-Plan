import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from vidkit.assets import ImageStore
from vidkit.audio import MarkdownScriptVoiceReader, SrtReader, WordSceneAligner
from vidkit.core import FocusCropPlanner, PaddedLanczosSampler, PillowFrameBlender, PlannedCameraFactory, SmoothStep, VidkitError
from vidkit.fx import SubtitleLayer
from vidkit.project import VideoProject
from vidkit.project.impl.layer_factories import standard_layer_registry
from vidkit.project.impl.project_video_builder import ProjectVideoBuilder
from vidkit.project.impl.transition_factories import standard_transition_registry
from vidkit.scene import CumulativeBoundary

SCRIPT = "## 2. Scenes\n| SC-1 | 0 | One two three four |\n| SC-2 | 1 | Five six seven eight |\n"
SRT = "1\n00:00:00,000 --> 00:00:04,000\nOne two three four\n\n2\n00:00:04,000 --> 00:00:08,000\nFive six seven eight\n"


def scenes_file(**changes) -> dict:
    data = {"tail": 1.0, "pictures": {"VA-01": "a.png"}, "voice_mean_db": -20, "sound_levels": {"SFX-01": [-12, -30]},
            "scenes": [{"name": "SC-1", "source": "The Met", "layers": [{"fx": "FX-01", "picture": "VA-01"}], "sfx": [{"id": "SFX-01", "at": {"say": "three", "plus": 0.5}}]},
                       {"name": "SC-2", "source": "The Met", "layers": [{"fx": "FX-01", "picture": "VA-01"}], "sfx": [{"id": "SFX-01", "at": {"say": "seven"}}]}]}
    data.update(changes)
    return data


def make_project(tmp: Path, data) -> VideoProject:
    (tmp / "images").mkdir()
    Image.new("RGB", (64, 64), (90, 90, 90)).save(tmp / "images" / "a.png")
    (tmp / "sounds").mkdir()
    (tmp / "sounds" / "SFX-01_x.mp3").write_bytes(b"x")
    (tmp / "script.md").write_text(SCRIPT, encoding="utf-8")
    (tmp / "s.srt").write_text(SRT, encoding="utf-8")
    (tmp / "scenes.json").write_text(data if isinstance(data, str) else json.dumps(data), encoding="utf-8")
    return VideoProject("VP-001", "t", "N", "en", 90, 160, 10, tmp, tmp / "script.md", tmp / "v.mp3", tmp / "s.srt", tmp / "images", tmp / "sounds", None, tmp / "out")


def builder() -> ProjectVideoBuilder:
    sampler = PaddedLanczosSampler()
    return ProjectVideoBuilder(ImageStore(), SrtReader(), MarkdownScriptVoiceReader(), WordSceneAligner(), standard_layer_registry(), standard_transition_registry(),
                               sampler, PillowFrameBlender(), PlannedCameraFactory(FocusCropPlanner(0.5, 160), SmoothStep()), CumulativeBoundary())


class TestProjectVideoBuilder(unittest.TestCase):
    def build(self, data):
        with tempfile.TemporaryDirectory() as tmp:
            return builder().build(make_project(Path(tmp), data))

    def test_length_comes_from_the_voice_and_the_tail(self):
        """VK-30: two scenes said in 8 s plus a 1 s tail make a 9 s video of 90 frames at 10 fps; the voice file is the first sound cue, at 0 s and its own level."""
        built = self.build(scenes_file())
        self.assertEqual((built.seconds, built.scene.composition.frames), (9.0, 90))
        self.assertEqual((built.cues[0].start, built.cues[0].gain_db), (0.0, 0.0))

    def test_a_sound_cue_sits_at_the_second_its_phrase_is_said_with_the_level_set_against_the_voice(self):
        """VK-30: "three" is word 2 of 4 over 0 to 4 s (2.0 s) plus 0.5 = 2.5 s in scene 1; "seven" is 4.0 + 2.0 = 6.0 s in the video; the level is
        voice mean (-20) + file offset (-12) - file mean (-30) = -2 dB."""
        cues = self.build(scenes_file()).cues[1:]
        self.assertEqual([(c.start, c.gain_db) for c in cues], [(2.5, -2.0), (6.0, -2.0)])

    def test_subtitles_of_a_scene_run_on_the_clock_of_that_scene(self):
        """VK-30: the second scene's cue (4 to 8 s of the voice) shows from 0 s of its own scene, with its own words and not those of scene 1."""
        scene = self.build(scenes_file()).scene
        layers = [p for p in scene.placed_layers() if isinstance(p.layer, SubtitleLayer)]
        by_scene = {p.scene_name: p.layer for p in layers}
        self.assertEqual(by_scene["SC-2"].text, "Five six seven eight")
        self.assertGreater(by_scene["SC-2"].amount(0.5), 0.9)
        self.assertEqual(by_scene["SC-1"].text, "One two three four")

    def test_loudness_is_read_from_the_file_and_absent_when_not_written(self):
        """Loudness (the data path only): `loudness` in the scene file reaches the build; without it the track is left as mixed."""
        self.assertIsNone(self.build(scenes_file()).loudness)
        built = self.build(scenes_file(loudness={"lufs": -14, "true_peak_db": -1.5}))
        self.assertEqual((built.loudness.lufs, built.loudness.true_peak_db), (-14.0, -1.5))

    def test_the_end_of_a_scene_and_a_say_moment_resolve_inside_the_scene(self):
        """VK-30: `"end"` is the scene's length (4 s for scene 1), a number is scene seconds, a phrase is the second it is said relative to the scene start."""
        from vidkit.audio import Cue, SceneSpan
        from vidkit.project.impl.speech_moment_resolver import SpeechMomentResolver
        cues = [Cue(0.0, 4.0, "One two three four"), Cue(4.0, 8.0, "Five six seven eight")]
        texts = {"SC-1": "One two three four", "SC-2": "Five six seven eight"}
        spans = {"SC-1": SceneSpan("SC-1", 0.0, 4.0), "SC-2": SceneSpan("SC-2", 4.0, 8.0)}
        r = SpeechMomentResolver(WordSceneAligner(), cues, texts, spans)
        self.assertEqual((r.at("SC-1", "end"), r.at("SC-2", 1.5), r.at("SC-2", {"say": "seven", "plus": -0.5})), (4.0, 1.5, 1.5))
        for bad in (True, "later", {"x": 1}):
            with self.assertRaises(VidkitError):
                r.at("SC-1", bad)
        with self.assertRaises(VidkitError) as cm:
            r.at("SC-9", 1.0)
        self.assertEqual(cm.exception.scene, "SC-9")


class TestBadSceneFiles(unittest.TestCase):
    """Review of tasks P, Q, R: every mistake in `scenes.json` is a VidkitError that names the file, and the scene when there is one."""

    def fails(self, data, scene=None):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(VidkitError) as cm:
                builder().build(make_project(Path(tmp), data))
        self.assertIn("scenes.json", str(cm.exception))
        self.assertIn("fix:", str(cm.exception))
        if scene:
            self.assertEqual(cm.exception.scene, scene)

    def test_broken_json_and_missing_keys(self):
        self.fails("{ not json")
        data = scenes_file()
        del data["pictures"]
        self.fails(data)
        data = scenes_file()
        del data["sound_levels"]
        self.fails(data)

    def test_names_that_do_not_exist_name_the_scene(self):
        data = scenes_file()
        data["scenes"][1]["layers"] = [{"fx": "FX-01", "picture": "VA-99"}]
        self.fails(data, "SC-2")
        data = scenes_file()
        data["scenes"][0]["layers"] = [{"fx": "FX-02", "camera": "nope", "picture": "VA-01"}]
        self.fails(data, "SC-1")
        data = scenes_file()
        data["scenes"][0]["sfx"] = [{"id": "SFX-77", "at": 1.0}]
        self.fails(data)

    def test_a_scene_not_in_the_script_and_scenes_in_the_wrong_order(self):
        data = scenes_file()
        data["scenes"][1]["name"] = "SC-99"
        self.fails(data, "SC-99")
        data = scenes_file()
        data["scenes"].reverse()
        self.fails(data)

    def test_values_out_of_range_are_not_raw_python_errors(self):
        self.fails(scenes_file(loudness={"lufs": 5}))
        data = scenes_file()
        data["scenes"][0]["layers"] = [{"fx": "FX-15", "entries": [["only", "one"]]}]
        self.fails(data, "SC-1")
        data = scenes_file()
        data["scenes"][0]["sfx"] = [{"id": "SFX-01", "at": -9.0}]
        self.fails(data, "SC-1")


class FakeLevels:
    """A level meter that knows the mean level of each file by name and records what it was asked."""

    def __init__(self, levels):
        self._levels, self.asked = levels, []

    def mean_db(self, path):
        self.asked.append(path.name)
        return self._levels[path.name]


class TestMeasuredLevels(unittest.TestCase):
    def build(self, data, meter):
        with tempfile.TemporaryDirectory() as tmp:
            b = builder()
            b._meter = meter
            return b.build(make_project(Path(tmp), data))

    def test_levels_left_out_of_the_scene_file_are_measured(self):
        """VK-30 (D-081): with `voice_mean_db` left out and the sound's file mean left out (`sound_levels` has only the offset), the voice file and the sound file are
        measured and the gain is voice mean (-20) + offset (-12) - file mean (-30) = -2 dB, the same as when they were written."""
        data = scenes_file()
        del data["voice_mean_db"]
        data["sound_levels"] = {"SFX-01": -12}
        meter = FakeLevels({"v.mp3": -20.0, "SFX-01_x.mp3": -30.0})
        cues = self.build(data, meter).cues
        self.assertEqual([c.gain_db for c in cues[1:]], [-2.0, -2.0])
        self.assertIn("v.mp3", meter.asked)

    def test_written_levels_need_no_meter_and_missing_ones_without_a_meter_are_an_error(self):
        """VK-30: the full table works with no meter (nothing is measured); a table with only the offset and no meter is a VidkitError that names the file and says what to
        write."""
        self.assertEqual(len(self.build(scenes_file(), None).cues), 3)
        data = scenes_file()
        data["sound_levels"] = {"SFX-01": -12}
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(VidkitError) as cm:
                builder().build(make_project(Path(tmp), data))
        self.assertIn("scenes.json", str(cm.exception))
        self.assertIn("fix:", str(cm.exception))
