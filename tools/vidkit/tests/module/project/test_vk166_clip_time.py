import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

from PIL import Image

from vidkit.assets import ImageStore
from vidkit.audio import SceneSpan
from vidkit.core import FocusCropPlanner, PaddedLanczosSampler, PillowFrameBlender, PlannedCameraFactory, SmoothStep, VidkitError
from vidkit.project import VideoProject
from vidkit.project.impl.clip_moment_resolver import ClipMomentResolver
from vidkit.project.impl.layer_factories import standard_layer_registry
from vidkit.project.impl.numeric_moment_resolver import NumericMomentResolver
from vidkit.project.impl.project_scene_builder import ProjectSceneBuilder
from vidkit.project.impl.scene_file_reader import SceneFileReader
from vidkit.project.impl.transition_factories import standard_transition_registry
from vidkit.scene import CumulativeBoundary

FPS = 10


def project(tmp: Path) -> VideoProject:
    (tmp / "images").mkdir()
    Image.new("RGB", (64, 64), (90, 90, 90)).save(tmp / "images" / "a.png")
    return VideoProject("VP-001", "t", "N", "en", 90, 160, FPS, tmp, tmp / "t.json", tmp / "v.wav", tmp / "s.srt", tmp / "images", tmp / "sounds", None, tmp / "out", timeline=True)


def builder() -> ProjectSceneBuilder:
    return ProjectSceneBuilder(ImageStore(), standard_layer_registry(), standard_transition_registry(), PaddedLanczosSampler(), PillowFrameBlender(),
                               PlannedCameraFactory(FocusCropPlanner(0.5, 160), SmoothStep()), CumulativeBoundary())


def scene(name: str, **keys) -> dict:
    return {"name": name, "source": "The Met", "layers": [{"fx": "FX-01", "picture": "VA-01"}], **keys}


def build(data: dict, starts=((0.0, 3.0), (3.0, 6.0), (6.0, 9.0))):
    with tempfile.TemporaryDirectory() as tmp:
        proj = project(Path(tmp))
        spec = SceneFileReader().read_data({"pictures": {"VA-01": "a.png"}, **data}, "t.json")
        spans = {s.name: SceneSpan(s.name, a, b) for s, (a, b) in zip(spec.scenes, starts)}
        return spec, builder().build_scene(spec, proj, spans, NumericMomentResolver(spans), [])[0]


class TestPerSceneJoin(unittest.TestCase):
    def test_vk166_per_scene_join_matches_rendered_slots(self):
        """VK-166: the transition into a scene is its own `join`, so a 0.5 s and a 1.0 s join sit in one video; each child scene runs on past its slot by the join after it, and the
        sequence's joins are the real ones (frames of the transition, not one shared value)."""
        data = {"scenes": [scene("A"), scene("B", join={"fx": "FX-11", "seconds": 0.5}), scene("C", join={"fx": "FX-11", "seconds": 1.0})]}
        spec, video = build(data)
        self.assertEqual([j.frames for j in video.joins], [5, 10])
        self.assertEqual([c.composition.frames for c in video.scenes], [30 + 5, 30 + 10, 30])
        self.assertEqual([s.frames for s in video.slots], [30, 30, 30])
        self.assertEqual(spec.scenes[1].join.seconds, 0.5)

    def test_vk166_old_path_without_scene_join_uses_the_one_join_of_the_file(self):
        """VK-166: a scene file that names no `join` in a scene gives every pair the file's `join` (the path of scenes.json is unchanged), and the pack's when the file has none."""
        _, video = build({"join": {"fx": "FX-11", "seconds": 0.3}, "scenes": [scene("A"), scene("B"), scene("C")]})
        self.assertEqual([j.frames for j in video.joins], [3, 3])
        _, pack_default = build({"scenes": [scene("A"), scene("B")]}, starts=((0.0, 3.0), (3.0, 6.0)))
        self.assertEqual(len(pack_default.joins), 1)


class TestClipTime(unittest.TestCase):
    def test_vk166_overlay_inner_times_are_clip_relative(self):
        """VK-166, timeline design 4.6: a layer with `times` `(index, offset, length)` reads every time in it from the start of its clip: a `span` of [0.5, "end"] on a clip that starts 2 s into a
        scene and lasts 3 s shows from 2.5 to 5.0 s of the scene, and an `emphasis.at` of 1.0 lands at 3.0 s; a layer without `times` keeps scene seconds."""
        card = {"fx": "FX-07", "lines": ["ONE", "TWO"], "span": [0.5, "end"], "emphasis": [{"text": "ONE", "at": 1.0}]}
        spec, _ = build({"scenes": [scene("A", layers=[card, {**card, "span": [0.5, "end"]}])]}, starts=((0.0, 9.0),))
        with tempfile.TemporaryDirectory() as tmp:
            timed = replace(spec.scenes[0], times=((0, 2.0, 3.0),))
            proj = project(Path(tmp))
            spans = {"A": SceneSpan("A", 0.0, 9.0)}
            video = builder().build_scene(replace(spec, scenes=(timed,)), proj, spans, NumericMomentResolver(spans), [])[0]
        first, second = [p.layer for p in video.scenes[0].placed_layers() if getattr(p.layer, "span", None) is not None][:2]
        self.assertEqual((first.span.start, first.span.end), (2.5, 5.0))
        self.assertEqual((second.span.start, second.span.end), (0.5, 9.0))
        self.assertEqual(first._emphasis, (("ONE", 3.0),))
        self.assertEqual(second._emphasis, (("ONE", 1.0),))

    def test_regression_layer_keys_count_from_the_clip_start(self):
        """VK-166, timeline design 4.1 and 4.6 (review of 2026-12-14): the `t` of a layer's `keys` is read from the start of its clip like `span` and `emphasis.at`: on a clip that starts 2 s into
        the scene, a key at `t` 0 sits at scene second 2.0 and a key at 1.0 at 3.0, so the layer is still at its first key on the clip's first frame; a layer without `times` keeps scene seconds."""
        moving = {"fx": "FX-01", "picture": "VA-01", "keys": [{"t": 0.0, "x": 0.0, "ease": "linear"}, {"t": 1.0, "x": 100.0}]}
        spec, _ = build({"scenes": [scene("A", layers=[moving, moving])]}, starts=((0.0, 9.0),))
        with tempfile.TemporaryDirectory() as tmp:
            timed = replace(spec.scenes[0], times=((0, 2.0, 3.0),))
            spans = {"A": SceneSpan("A", 0.0, 9.0)}
            video = builder().build_scene(replace(spec, scenes=(timed,)), project(Path(tmp)), spans, NumericMomentResolver(spans), [])[0]
        clip, plain = [p.layer for p in video.scenes[0].placed_layers() if hasattr(p.layer, "transform_at")][:2]
        self.assertEqual([clip.transform_at(t)[0] for t in (2.0, 2.5, 3.0)], [0.0, 50.0, 100.0])
        self.assertEqual([plain.transform_at(t)[0] for t in (0.0, 0.5, 1.0)], [0.0, 50.0, 100.0])

    def test_vk166_clip_resolver_adds_the_offset_and_ends_at_the_clip(self):
        """VK-166: `ClipMomentResolver` turns a number x into offset + x and "end" into offset + length; a phrase goes to the scene's resolver, which refuses it on a timeline with a fix."""
        spans = {"S": SceneSpan("S", 0.0, 9.0)}
        r = ClipMomentResolver(NumericMomentResolver(spans), 2.0, 3.0)
        self.assertEqual((r.at("S", 0.0), r.at("S", 1.25), r.at("S", "end")), (2.0, 3.25, 5.0))
        with self.assertRaises(VidkitError) as cm:
            r.at("S", {"say": "hello"})
        self.assertIn("seconds", cm.exception.fix)
        with self.assertRaises(VidkitError):
            ClipMomentResolver(NumericMomentResolver(spans), 0.0, 0.0)
        with self.assertRaises(VidkitError):
            NumericMomentResolver(spans).at("nope", 1.0)


if __name__ == "__main__":
    unittest.main()
