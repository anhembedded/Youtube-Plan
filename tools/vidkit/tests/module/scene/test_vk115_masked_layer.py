"""Tests for `PillowBlender` and `MaskedLayer` (VK-115)."""
import unittest
from PIL import Image

from vidkit.core import Composition, Ctx, PillowBlender, PillowCanvas, PillowCanvasFactory, PillowTextRenderer, Span, Theme
from vidkit.scene import Layer, LayerKind, MaskedLayer


class _SolidLayer(Layer):
    @property
    def kind(self) -> LayerKind: return LayerKind.OVERLAY
    @property
    def span(self) -> Span: return Span(0.0, 1.0)
    @property
    def source(self) -> str: return ""
    @property
    def text(self) -> str: return ""
    def draw(self, canvas, t, ctx) -> None:
        canvas.fill((100, 100, 100))


class TestVk115MaskedLayer(unittest.TestCase):
    def test_vk115_blender_modes_and_masked_layer(self):
        """VK-115: PillowBlender multiply + MaskedLayer box mask preserves outside pixels."""
        base = Image.new("RGBA", (16, 16), (200, 200, 200, 255))
        top = Image.new("RGBA", (16, 16), (128, 128, 128, 255))
        out = PillowBlender().blend(base, top, "multiply")
        self.assertLess(out.getpixel((8, 8))[0], 120)

        canvas = PillowCanvas((16, 16), (200, 200, 200))
        ctx = Ctx(Theme(), None, None, PillowTextRenderer(), canvas_factory=PillowCanvasFactory())
        masked = MaskedLayer(_SolidLayer(), PillowBlender(), mode="normal", mask_box=(4, 4, 12, 12))
        masked.draw(canvas, 0.5, ctx)
        self.assertEqual(canvas.image.getpixel((0, 0))[:3], (200, 200, 200))
        self.assertEqual(canvas.image.getpixel((8, 8))[:3], (100, 100, 100))
