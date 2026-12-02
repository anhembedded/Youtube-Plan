"""Tests for `AnimatedLayer`, `KeyframeLayerMotion`, `named_motion_keys` (VK-114)."""
import unittest

from vidkit.core import Composition, Ctx, PillowCanvas, PillowCanvasFactory, PillowTextRenderer, Span, Theme
from vidkit.scene import AnimatedLayer, KeyframeLayerMotion, Layer, LayerKind, named_motion_keys


class _DummyLayer(Layer):
    @property
    def kind(self) -> LayerKind: return LayerKind.OVERLAY
    @property
    def span(self) -> Span: return Span(0.0, 2.0)
    @property
    def source(self) -> str: return ""
    @property
    def text(self) -> str: return ""
    def draw(self, canvas, t, ctx) -> None:
        canvas.fill((200, 100, 50))


class TestVk114AnimatedLayer(unittest.TestCase):
    def test_vk114_named_motion_and_animated_layer_draw(self):
        """VK-114: AnimatedLayer applies KeyframeLayerMotion and reports transform_at & motion_samples."""
        keys = named_motion_keys(enter="rise", exit_name="fade", span=Span(0.0, 2.0))
        layer = AnimatedLayer(_DummyLayer(), KeyframeLayerMotion(keys))
        self.assertTrue(layer.moving)
        self.assertEqual(layer.transform_at(0.0)[1], 40.0)
        self.assertEqual(layer.transform_at(1.0)[3], 1.0)
        ctx = Ctx(Theme(), None, None, PillowTextRenderer(), canvas_factory=PillowCanvasFactory())
        samples = layer.motion_samples((0.0, 0.2, 0.4), ctx)
        self.assertEqual(len(samples), 3)
        canvas = PillowCanvas((32, 32), (0, 0, 0))
        layer.draw(canvas, 1.0, ctx)
        self.assertEqual(canvas.image.getpixel((16, 16))[:3], (200, 100, 50))
