"""Tests for `AnimatedTextLayer` (VK-118), `AnchoredShapeLayer` (VK-119), `ParallaxLayer` (VK-120)."""
import unittest
from PIL import Image

from vidkit.core import (
    CameraBox, CameraKey, Ctx, FocusCropPlanner, LinearEasing, Picture,
    PillowCanvas, PillowTextRenderer, PlannedCameraFactory, Span, TextStyle, Theme,
)
from vidkit.fx import AnchoredShapeLayer, AnimatedTextLayer, CameraShapeAnchor, DefaultTextAnimator, ParallaxLayer
from tests.fakes.doubles import FakeFontSource


class TestVk118To120AiFirstFx(unittest.TestCase):
    def test_vk118_text_animator_and_bounds(self):
        """VK-118: AnimatedTextLayer reserves full-sentence bounds and reveals words over time."""
        ctx = Ctx(Theme(), FakeFontSource(), None, PillowTextRenderer())
        layer = AnimatedTextLayer("one two three", Span(0.0, 2.0), (10, 20), TextStyle((255, 255, 255)), mode="word_pop", stagger_s=1.0, size=24)
        self.assertEqual(DefaultTextAnimator().visible_text("one two three", 0.5, "word_pop"), "one two")
        canvas = PillowCanvas((320, 120), (0, 0, 0))
        layer.draw(canvas, 0.5, ctx)
        self.assertIsNotNone(layer.bounds(0.5, ctx, (320, 120)))

    def test_vk119_anchored_shape_projection(self):
        """VK-119: AnchoredShapeLayer projects subject box through Camera to screen coordinates."""
        cam = PlannedCameraFactory(FocusCropPlanner(1.0, 900), LinearEasing()).build(
            [CameraKey(0.0, CameraBox(800, 450, 1600)), CameraKey(2.0, CameraBox(800, 450, 1600))], (1600, 900), (1600, 900)
        )
        r = CameraShapeAnchor().to_screen(cam, 1.0, (200, 100, 600, 500), (1600, 900))
        self.assertTrue(r.x0 < r.x1 and r.y0 < r.y1)
        layer = AnchoredShapeLayer(cam, (200, 100, 600, 500), Span(0.0, 2.0), shape="circle", label="Target")
        canvas = PillowCanvas((1600, 900), (0, 0, 0))
        layer.draw(canvas, 1.0, Ctx(Theme(), FakeFontSource(), None, PillowTextRenderer()))

    def test_vk120_parallax_layer_and_motion_samples(self):
        """VK-120: ParallaxLayer shifts depth layers and emits motion_samples."""
        bg = Picture(Image.new("RGBA", (64, 64), (20, 30, 40, 255)), (20, 30, 40))
        fg = Picture(Image.new("RGBA", (64, 64), (200, 180, 120, 128)), (200, 180, 120))
        layer = ParallaxLayer(((bg, 0.2), (fg, 1.0)), Span(0.0, 2.0), "Test", amplitude_px=40.0)
        ctx = Ctx(Theme(), None, None, PillowTextRenderer())
        samples = layer.motion_samples((0.0, 1.0, 2.0), ctx)
        self.assertEqual(len(samples), 3)
        self.assertEqual(samples[2][1], 40.0)
        canvas = PillowCanvas((64, 64), (0, 0, 0))
        layer.draw(canvas, 1.0, ctx)
