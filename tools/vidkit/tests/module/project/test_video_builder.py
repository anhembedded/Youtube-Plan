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


class TestNichePackAndLanguages(unittest.TestCase):
    """VK-36 (D-077) and VK-38: what a niche decides comes from its pack, and the two languages of a video share one timeline."""

    def build(self, data, project_changes=None, pack=None, maps=None):
        from dataclasses import replace
        from vidkit.project import NichePack
        with tempfile.TemporaryDirectory() as tmp:
            project = make_project(Path(tmp), data)
            if project_changes:
                project = replace(project, **project_changes(Path(tmp)))
            b = builder()
            b._pack, b._maps = pack or NichePack("default"), maps
            return b.build(project)

    def test_a_second_pack_with_other_rules_builds_the_same_scenes_with_other_lint_and_no_core_change(self):
        """VK-36: the same scene file (no source line on any scene) gives lint errors under a pack that requires source lines and none under a pack that switches every
        rule off; only the pack changed."""
        from vidkit.project import LintSettings, NichePack
        from vidkit.project.impl.video_build_cli import lint_rules
        from vidkit.qa import RuleLinter
        from tests.fakes.doubles import make_ctx
        data = scenes_file()
        for sc in data["scenes"]:
            sc["source"] = ""
        strict, lax = NichePack("a", lint=LintSettings(None, None, True, False)), NichePack("b", lint=LintSettings())
        ctx = make_ctx()
        for pack, expected in ((strict, True), (lax, False)):
            scene = self.build(data, pack=pack).scene
            errors = [f for f in RuleLinter(lint_rules(pack, ctx)).run(scene) if f.severity == "error"]
            self.assertEqual(bool(errors), expected, pack.name)

    def test_the_default_join_the_loudness_and_the_subtitle_style_come_from_the_pack_and_the_file_can_override_them(self):
        """VK-36: the pack's join seconds set the overlap, its loudness reaches the build when the file has none, its subtitle style (word highlight) reaches the subtitle
        layers, and a `subtitle` entry of a scene overrides the pack for that scene."""
        from vidkit.core import Loudness
        from vidkit.project import JoinSettings, NichePack, SubtitleStyle
        pack = NichePack("p", join=JoinSettings("FX-11", 1.0), loudness=Loudness(-16.0, -2.0), subtitles=SubtitleStyle(highlight=True))
        built = self.build(scenes_file(), pack=pack)
        self.assertEqual(built.scene.joins[0].frames, 10)
        self.assertEqual((built.loudness.lufs, built.loudness.true_peak_db), (-16.0, -2.0))
        layers = {p.scene_name: p.layer for p in built.scene.placed_layers() if isinstance(p.layer, SubtitleLayer)}
        self.assertTrue(layers["SC-1"]._highlight)
        data = scenes_file()
        data["scenes"][1]["subtitle"] = {"highlight": False}
        layers = {p.scene_name: p.layer for p in self.build(data, pack=pack).scene.placed_layers() if isinstance(p.layer, SubtitleLayer)}
        self.assertEqual((layers["SC-1"]._highlight, layers["SC-2"]._highlight), (True, False))

    def test_a_map_the_niche_forbids_stops_the_build_naming_the_scene(self):
        """VK-17: a layer entry that says its map draws a forbidden layer is a VidkitError naming the scene; a clean map builds."""
        from vidkit.project import MapPolicy, PolicyMapChecker
        maps = PolicyMapChecker(MapPolicy(("country_borders",), ("Hoàng Sa",)))
        data = scenes_file()
        data["scenes"][0]["layers"].append({"fx": "FX-01", "picture": "VA-01", "map": {"layers": ["coastline"], "names": ["Hà Nội"]}})
        self.assertEqual(len(self.build(data, maps=maps).scene.joins), 1)
        data["scenes"][0]["layers"][-1]["map"]["layers"].append("country_borders")
        with tempfile.TemporaryDirectory() as tmp:
            b = builder()
            b._maps = maps
            with self.assertRaises(VidkitError) as cm:
                b.build(make_project(Path(tmp), data))
        self.assertEqual(cm.exception.scene, "SC-1")
        self.assertIn("country_borders", str(cm.exception))

    def test_the_same_scene_file_serves_two_languages_with_their_own_texts_and_phrases(self):
        """VK-38: one scene file with a `$lang` text and a `phrases` table for `vi` builds for `en` with the English text and the English phrase, and for `vi` with the
        Vietnamese text and the moment found by the Vietnamese phrase; the timeline (the scenes and their order) is the same."""
        data = scenes_file()
        data["scenes"][0]["layers"].append({"fx": "FX-09", "lines": {"$lang": {"en": ["Which one?"], "vi": ["Chọn thanh nào?"]}}})
        data["phrases"] = {"vi": {"three": "ba"}}
        en = self.build(data)
        text_en = [getattr(p.layer, "text", "") for p in en.scene.placed_layers()]
        self.assertIn("Which one?", " ".join(text_en))
        def to_vi(tmp):
            (tmp / "script.md").write_text("## 2. Scenes\n| SC-1 | 0 | Một hai ba bốn |\n| SC-2 | 1 | Năm sáu bảy tám |\n", encoding="utf-8")
            (tmp / "s.srt").write_text("1\n00:00:00,000 --> 00:00:04,000\nMột hai ba bốn\n\n2\n00:00:04,000 --> 00:00:08,000\nNăm sáu bảy tám\n", encoding="utf-8")
            return {"lang": "vi"}
        data["scenes"][1]["sfx"][0]["at"] = {"say": "seven"}
        data["phrases"]["vi"]["seven"] = "bảy"
        data["scenes"][0]["sfx"][0]["at"] = {"say": "three", "plus": 0.5}
        vi = self.build(data, to_vi)
        self.assertIn("Chọn thanh nào?", " ".join(getattr(p.layer, "text", "") for p in vi.scene.placed_layers()))
        self.assertEqual([(c.start, c.gain_db) for c in vi.cues[1:]], [(c.start, c.gain_db) for c in en.cues[1:]])
        self.assertEqual((vi.seconds, [p.scene_name for p in vi.scene.placed_layers()][:1]), (en.seconds, ["SC-1"]))

    def test_a_text_without_the_language_asked_for_is_an_error_naming_the_file(self):
        """VK-38: a `$lang` object that has no `vi` version, built for `vi`, is a VidkitError that names the scene file and lists the languages it has."""
        from vidkit.project.impl.scene_file_guard import localize
        with self.assertRaises(VidkitError) as cm:
            localize({"lines": {"$lang": {"en": ["Hi"]}}}, "vi", "scenes.json")
        self.assertIn("scenes.json", str(cm.exception))
        self.assertIn("en", str(cm.exception))
        self.assertEqual(localize({"a": [{"$lang": {"en": 1, "vi": 2}}]}, "vi", "f"), {"a": [2]})


class TestReviewFindingsOfV(unittest.TestCase):
    """Gaps found by the independent review of task V (D-070, D-082)."""

    def build_with(self, pack, data=None, lang=None):
        from dataclasses import replace
        from vidkit.project.impl.video_build_cli import compose_video
        with tempfile.TemporaryDirectory() as tmp:
            project = make_project(Path(tmp), data or scenes_file())
            if lang:
                project = replace(project, lang=lang)
            return compose_video(project, pack)

    def test_compose_video_hands_the_pack_to_the_image_store_the_camera_and_the_map_check(self):
        """VK-36: `compose_video` wires the pack: a cap smaller than the picture file stops the build (ImageTooLarge), the focus of the camera planner is the pack's, and
        a map the pack forbids stops the build; with a roomy cap and no map the same project builds."""
        from unittest import mock
        from vidkit.assets import ImageTooLarge
        from vidkit.project import AssetSettings, MapPolicy, NichePack
        with self.assertRaises(ImageTooLarge):
            self.build_with(NichePack("p", assets=AssetSettings(10)))
        built, ctx, linter = self.build_with(NichePack("p", assets=AssetSettings(10_000_000)))
        self.assertEqual(len(built.scene.joins), 1)
        with mock.patch("vidkit.project.impl.video_build_cli.FocusCropPlanner") as planner:
            planner.side_effect = lambda focus, height: __import__("vidkit.core", fromlist=["FocusCropPlanner"]).FocusCropPlanner(focus, height)
            self.build_with(NichePack("p", focus_height=0.7))
        self.assertEqual(planner.call_args.args, (0.7, 160))
        data = scenes_file()
        data["scenes"][0]["layers"].append({"fx": "FX-01", "picture": "VA-01", "map": {"layers": ["country_borders"]}})
        with self.assertRaises(VidkitError) as cm:
            self.build_with(NichePack("p", map=MapPolicy(("country_borders",))), data)
        self.assertEqual(cm.exception.scene, "SC-1")

    def test_a_map_entry_without_its_declaration_is_refused_when_the_pack_requires_it(self):
        """VK-17: with `declare_for` naming FX-08, an FX-08 entry that does not say what its map draws is a VidkitError naming the scene (MAP-UNDECLARED); declared, it
        builds; a pack that requires nothing lets it pass."""
        from vidkit.project import MapPolicy, NichePack
        data = scenes_file()
        data["scenes"][0]["layers"] = [{"fx": "FX-08", "camera": "main", "points": [[10, 10], [50, 50]]}]
        data["scenes"][0]["cameras"] = {"main": {"picture": "VA-01", "keys": [{"t": 0, "x": 32, "y": 32, "w": 40}]}}
        strict = NichePack("p", map=MapPolicy(("country_borders",), (), ("FX-08",)))
        with self.assertRaises(VidkitError) as cm:
            self.build_with(strict, data)
        self.assertIn("MAP-UNDECLARED", str(cm.exception))
        self.assertEqual(cm.exception.scene, "SC-1")
        self.build_with(NichePack("p"), data)
        data["scenes"][0]["layers"][0]["map"] = {"layers": ["coastline"], "names": ["Hanoi"]}
        self.build_with(strict, data)

    def test_a_phrase_with_no_version_for_the_language_of_the_voice_says_which_table_is_missing_it(self):
        """VK-38: a scene file written in `en` and built for `vi` with a `say` phrase that has no entry in `phrases.vi` is a VidkitError naming the scene and the phrase
        (it said the phrase was not in the voice-over, which blamed the wrong thing)."""
        data = scenes_file()
        data["lang"], data["phrases"] = "en", {"vi": {"three": "ba"}}
        data["scenes"][1]["sfx"][0]["at"] = {"say": "seven"}
        data["phrases"]["vi"]["other"] = "khác"

        def to_vi(tmp):
            (tmp / "script.md").write_text("## 2. Scenes\n| SC-1 | 0 | Một hai ba bốn |\n| SC-2 | 1 | Năm sáu bảy tám |\n", encoding="utf-8")
            (tmp / "s.srt").write_text("1\n00:00:00,000 --> 00:00:04,000\nMột hai ba bốn\n\n2\n00:00:04,000 --> 00:00:08,000\nNăm sáu bảy tám\n", encoding="utf-8")
            return {"lang": "vi"}
        with tempfile.TemporaryDirectory() as tmp:
            from dataclasses import replace
            project = make_project(Path(tmp), data)
            project = replace(project, **to_vi(Path(tmp)))
            with self.assertRaises(VidkitError) as cm:
                builder().build(project)
        self.assertEqual(cm.exception.scene, "SC-2")
        self.assertIn("phrases", str(cm.exception))
        self.assertIn("seven", str(cm.exception))

    def test_the_scenes_follow_a_longer_voice_in_the_second_language_and_keep_their_order(self):
        """VK-38: when the Vietnamese voice is 12 s instead of 8 s (scene 2 is 8 s, not 4 s), the second scene is longer in the build, the order of the scenes is the same and
        the sound at its phrase moves with the voice."""
        data = scenes_file()
        data["lang"], data["phrases"] = "en", {"vi": {"three": "ba", "seven": "bảy"}}

        def to_vi(tmp):
            (tmp / "script.md").write_text("## 2. Scenes\n| SC-1 | 0 | Một hai ba bốn |\n| SC-2 | 1 | Năm sáu bảy tám |\n", encoding="utf-8")
            (tmp / "s.srt").write_text("1\n00:00:00,000 --> 00:00:04,000\nMột hai ba bốn\n\n2\n00:00:04,000 --> 00:00:12,000\nNăm sáu bảy tám\n", encoding="utf-8")
            return {"lang": "vi"}
        en = TestNichePackAndLanguages().build(data)
        vi = TestNichePackAndLanguages().build(data, to_vi)
        self.assertEqual(vi.seconds - en.seconds, 4.0)
        self.assertEqual([c.start for c in vi.cues[1:]], [2.5, 4.0 + 4.0 * 2 / 4 * 2])
        self.assertEqual([p.scene_name for p in vi.scene.placed_layers()][:1], ["SC-1"])


class TestLocalizeEdges(unittest.TestCase):
    def test_regression_odd_lang_objects_are_errors_naming_where_they_are(self):
        """Review of V (2026-11-12): a `$lang` object with a sibling key was left in the data, a non-object value raised TypeError and `null` gave None; each is a VidkitError
        that names the place in the file."""
        from vidkit.project.impl.scene_file_guard import localize
        for bad in ({"a": {"$lang": {"en": 1}, "x": 3}}, {"a": {"$lang": 5}}, {"a": [{"$lang": [1, 2]}]}, {"a": {"$lang": {"vi": None}}}):
            with self.assertRaises(VidkitError) as cm:
                localize(bad, "vi" if "vi" in str(bad) else "en", "scenes.json")
            self.assertIn("scenes.json", str(cm.exception))
            self.assertIn("$.a", str(cm.exception))


class TestSituationInputs(unittest.TestCase):
    def test_bad_input_is_a_vidkit_error_with_a_fix(self):
        """VK-37: an empty source, a route of one point, a map camera outside the picture are VidkitErrors; the archive note is a parameter (a Vietnamese video can say `ảnh tư
        liệu`)."""
        from tests.fakes.doubles import make_picture
        from vidkit.core import CameraBox, Composition, FocusCropPlanner, PaddedLanczosSampler, PlannedCameraFactory, SmoothStep
        from vidkit.niche import ArchivePhotoRequest, ArchivePhotoUseCase, ComparisonRequest, ComparisonUseCase, MapJourneyRequest, MapJourneyUseCase
        comp, pic = Composition(136, 240, 10, 3.0), make_picture()
        cameras = PlannedCameraFactory(FocusCropPlanner(0.5, 240), SmoothStep())
        with self.assertRaises(VidkitError):
            ArchivePhotoUseCase().build(ArchivePhotoRequest(pic, "x", "  ", comp))
        with self.assertRaises(VidkitError):
            ComparisonUseCase(PaddedLanczosSampler()).build(ComparisonRequest(pic, pic, (0, 0, 10, 10), (0, 0, 10, 10), "", comp))
        with self.assertRaises(VidkitError) as cm:
            MapJourneyUseCase(PaddedLanczosSampler(), cameras).build(MapJourneyRequest(pic, CameraBox(100, 100, 200), ((1, 1),), "NE", comp))
        self.assertIn("two points", str(cm.exception))
        with self.assertRaises(VidkitError):
            MapJourneyUseCase(PaddedLanczosSampler(), cameras).build(MapJourneyRequest(pic, CameraBox(9999, 100, 200), ((1, 1), (5, 5)), "NE", comp))
        scene = ArchivePhotoUseCase().build(ArchivePhotoRequest(pic, "x", "Bảo tàng Met", comp, "(ảnh tư liệu)"))
        self.assertIn("(ảnh tư liệu)", " ".join(getattr(layer, "text", "") for layer in scene.layers))
