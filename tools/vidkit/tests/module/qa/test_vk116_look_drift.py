"""Tests for `LookDriftRule` (`LINT-LOOK-DRIFT`) and `FfmpegGrader` (VK-116)."""
import unittest

from vidkit.core import Composition, Ctx, PillowCanvasFactory, PillowTextRenderer, Span, Theme
from vidkit.media import FfmpegGrader
from vidkit.qa import LookDriftRule
from vidkit.scene import Layer, LayerKind, LayeredScene


class _WarmLayer(Layer):
    @property
    def kind(self) -> LayerKind: return LayerKind.IMAGE
    @property
    def span(self) -> Span: return Span(0.0, 1.0)
    @property
    def source(self) -> str: return "Test"
    @property
    def text(self) -> str: return ""
    def draw(self, canvas, t, ctx) -> None:
        canvas.fill((220, 100, 40))


class TestVk116LookDrift(unittest.TestCase):
    def test_vk116_look_drift_rule_and_grader_api(self):
        """VK-116: LookDriftRule flags warm/cool drift and is silent when target_warmth is None."""
        ctx = Ctx(Theme(), None, None, PillowTextRenderer())
        scene = LayeredScene("SC-1", Composition(32, 18, 10, 1.0), (_WarmLayer(),), canvas_factory=PillowCanvasFactory())
        self.assertEqual(LookDriftRule(target_warmth=None, ctx=ctx).check(scene), [])
        findings = LookDriftRule(target_warmth=0.0, max_drift=20.0, ctx=ctx).check(scene)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].code, "LINT-LOOK-DRIFT")
        self.assertTrue(callable(FfmpegGrader().grade_video))
