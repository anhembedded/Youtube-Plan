"""Tests for `DefaultMotionAnalyzer`/`video-motion` (VK-125), `resolve_named_transition` (VK-126), `JsonSchemaRemotionPropChecker` (VK-127)."""
import json
import unittest
from pathlib import Path

from vidkit.core import Composition, Ctx, PillowTextRenderer, Span, Theme, VidkitError
from vidkit.intent import resolve_named_transition
from vidkit.project.impl.remotion_prop_checker import JsonSchemaRemotionPropChecker
from vidkit.qa import DefaultMotionAnalyzer
from vidkit.scene import AnimatedLayer, KeyframeLayerMotion, Layer, LayerKind, LayeredScene, named_motion_keys


class _StaticLayer(Layer):
    @property
    def kind(self) -> LayerKind: return LayerKind.OVERLAY
    @property
    def span(self) -> Span: return Span(0.0, 2.0)
    @property
    def source(self) -> str: return ""
    @property
    def text(self) -> str: return ""
    def draw(self, canvas, t, ctx) -> None:
        return None


class TestVk125To127(unittest.TestCase):
    def test_vk125_motion_analyzer_reports_speed_and_stillness(self):
        """VK-125: DefaultMotionAnalyzer computes max_speed_px_s, still_seconds, pan_px, blur_active."""
        keys = named_motion_keys(enter="slide_left", span=Span(0.0, 2.0))
        anim = AnimatedLayer(_StaticLayer(), KeyframeLayerMotion(keys))
        scene = LayeredScene("SC-1", Composition(100, 100, 10, 2.0), (anim,))
        rows = DefaultMotionAnalyzer().analyze(scene, Ctx(Theme(), None, None, PillowTextRenderer()))
        self.assertEqual(len(rows), 1)
        self.assertGreater(rows[0]["max_speed_px_s"], 0.0)
        self.assertGreater(rows[0]["pan_px"], 0.0)

    def test_vk126_named_transition_and_difflib_fix(self):
        """VK-126: resolve_named_transition returns pack config or raises VidkitError with difflib fix."""
        transitions = {"archive_dissolve": {"kind": "crossfade", "seconds": 0.4}}
        self.assertEqual(resolve_named_transition("archive_dissolve", transitions)["seconds"], 0.4)
        with self.assertRaises(VidkitError) as ctx:
            resolve_named_transition("archive_disolve", transitions, pointer="/scenes/0/shots/0/transition")
        self.assertIn("archive_dissolve", ctx.exception.fix or "")

    def test_vk127_remotion_prop_checker_validates_shared_components(self):
        """VK-127: JsonSchemaRemotionPropChecker validates against shared remotion_components.json."""
        reg_path = Path(__file__).resolve().parents[3] / "remotion" / "src" / "shared" / "remotion_components.json"
        reg = json.loads(reg_path.read_text(encoding="utf-8"))
        checker = JsonSchemaRemotionPropChecker()
        checker.check("LowerThird", {"title": "Saigon 1963"}, reg)
        with self.assertRaises(VidkitError) as ctx:
            checker.check("LowerThird", {"title": 123}, reg, pointer="/motions/m1")
        self.assertIn("/motions/m1/props/title", ctx.exception.pointer or "")
