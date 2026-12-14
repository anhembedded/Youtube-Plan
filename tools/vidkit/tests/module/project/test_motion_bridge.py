"""Module tests for ProjectVideoBuilder `motions` fail-fast validation, lazy lint/still/sequence modes, and MapPolicy (VK-91)."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from tests.fakes.doubles import FakeMotionRenderer, make_ctx
from tests.module.project.test_video_builder import make_project, scenes_file
from vidkit.assets import ImageStore
from vidkit.audio import MarkdownScriptVoiceReader, SrtReader, WordSceneAligner
from vidkit.core import FocusCropPlanner, PaddedLanczosSampler, PillowFrameBlender, PlannedCameraFactory, SmoothStep, VidkitError
from vidkit.fx import FootageLayer
from vidkit.media import ContentAddressedMotionCache, FfmpegFootageSource
from tests.fakes.scene_file_builder import SceneFileVideoBuilder as ProjectVideoBuilder
from vidkit.project import LintSettings, MapPolicy, NichePack, PolicyMapChecker
from vidkit.project.impl.layer_factories import standard_layer_registry
from vidkit.project.impl.transition_factories import standard_transition_registry
from vidkit.scene import CumulativeBoundary


def _sample_map_motion() -> dict:
    return {
        "component": "HistoricalMap",
        "alpha": "straight_rgba",
        "props": {
            "window": [38.0, 145.0, 10.0, 58.0],
            "title": "Silk Road Relay",
            "routes": [{"id": "main", "tier": "gold", "points": [[47.13, 34.39], [135.81, 34.69]]}],
            "stops": [{"id": "nara", "lon": 135.81, "lat": 34.69, "name": "NARA"}],
        },
    }


def _make_builder(root: Path, renderer: FakeMotionRenderer, pack: NichePack) -> ProjectVideoBuilder:
    cache = ContentAddressedMotionCache(root / "motion_cache", renderer)
    footage = FfmpegFootageSource(root / "footage_cache", ffmpeg="no-such-ffmpeg")
    return ProjectVideoBuilder(
        ImageStore(), SrtReader(), MarkdownScriptVoiceReader(), WordSceneAligner(),
        standard_layer_registry(), standard_transition_registry(),
        PaddedLanczosSampler(), PillowFrameBlender(),
        PlannedCameraFactory(FocusCropPlanner(0.5, 160), SmoothStep()),
        CumulativeBoundary(), pack=pack, maps=PolicyMapChecker(pack.map),
        footage=footage, motion_cache=cache,
    )


class TestMotionBridgeInProjectBuild(unittest.TestCase):
    def test_motions_lint_without_chromium_supports_still_and_renders_with_pack_tokens(self) -> None:
        """VK-91: compose/lint builds LazyMotionFootageClip with 0 renders, video-frame still uses render_still, full draw caches sequence."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            renderer = FakeMotionRenderer()
            pack = NichePack("AMN-8", lint=LintSettings(source_line=True, text_overlap=True), map=MapPolicy(forbidden_names=("Paracel Islands",), declare_for=("FX-08",)))
            data = scenes_file()
            data["motions"] = {"VA-M1": _sample_map_motion()}
            data["scenes"][0]["layers"] = [
                {"fx": "FX-17", "clip": "VA-M1", "transparent": True, "fit": "contain", "source": "Natural Earth PD", "map": {"layers": ["land"], "names": ["Samarkand", "Nara"]}, "span": [0.0, 2.0]}
            ]
            ok_dir = root / "ok"
            ok_dir.mkdir(parents=True, exist_ok=True)
            project = make_project(ok_dir, data)
            (root / "ok" / "images").mkdir(parents=True, exist_ok=True)
            built = _make_builder(root, renderer, pack).build(project)
            fls = [p.layer for p in built.scene.placed_layers() if isinstance(p.layer, FootageLayer)]
            self.assertEqual(len(fls), 1)
            self.assertTrue(fls[0]._transparent)
            self.assertEqual((len(renderer.calls), len(renderer.stills)), (0, 0))
            self.assertGreaterEqual(len(fls[0]._clip.layout_boxes()), 4)

            fls[0]._clip.still_only = True
            built.scene.frame(0.5, make_ctx())
            self.assertEqual((len(renderer.calls), len(renderer.stills)), (0, 1))

            fls[0]._clip.still_only = False
            built.scene.frame(0.5, make_ctx())
            self.assertEqual(len(renderer.calls), 1)
            self.assertEqual(renderer.calls[0]["theme_pack"]["name"], "AMN-8")

    def test_fail_fast_validation_rejects_bad_motion_schema_and_map_policy_before_renderer_starts(self) -> None:
        """VK-91, VK-42: invalid alpha, non-positive seconds, out-of-range coordinates or forbidden map names fail fast with 0 renderer calls."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            renderer = FakeMotionRenderer()
            pack = NichePack("AMN-8", map=MapPolicy(forbidden_names=("Paracel Islands",), declare_for=("FX-08",)))
            vb = _make_builder(root, renderer, pack)

            base = scenes_file()
            base["motions"] = {"VA-M1": _sample_map_motion()}
            base["scenes"][0]["layers"] = [
                {"fx": "FX-17", "clip": "VA-M1", "source": "Natural Earth PD", "map": {"layers": ["land"], "names": ["Nara"]}, "span": [0.0, 2.0]}
            ]
            bad_variants = [
                ("alpha", {"alpha": "premultiplied"}),
                ("seconds", {"seconds": 0}),
                ("window", {"props": {**base["motions"]["VA-M1"]["props"], "window": [150.0, 30.0, 10.0, 50.0]}}),
                ("route", {"props": {**base["motions"]["VA-M1"]["props"], "routes": [{"id": "r", "tier": "gold", "points": [[299.0, 30.0], [120.0, 35.0]]}]}}),
            ]
            for idx, (label, patch_dict) in enumerate(bad_variants):
                d = json.loads(json.dumps(base))
                d["motions"]["VA-M1"].update(patch_dict)
                pdir = root / f"bad_{label}_{idx}"
                pdir.mkdir(parents=True, exist_ok=True)
                with self.assertRaises(VidkitError) as caught:
                    vb.build(make_project(pdir, d))
                self.assertIn("fix:", str(caught.exception))

            pol = json.loads(json.dumps(base))
            pol["scenes"][0]["layers"][0]["map"]["names"] = ["Paracel Islands"]
            pdir = root / "bad_policy"
            pdir.mkdir(parents=True, exist_ok=True)
            with self.assertRaises(VidkitError) as caught:
                vb.build(make_project(pdir, pol))
            self.assertIn("Paracel Islands", str(caught.exception))
            self.assertEqual((len(renderer.calls), len(renderer.stills)), (0, 0))


if __name__ == "__main__":
    unittest.main()
