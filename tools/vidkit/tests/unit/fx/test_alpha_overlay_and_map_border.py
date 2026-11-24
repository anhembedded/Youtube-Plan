"""Unit tests for ImageLayer/PanTiltReveal transparent alpha compositing and MapPlate border options (VK-87)."""
from __future__ import annotations

from types import SimpleNamespace
import unittest
from PIL import Image

from vidkit.core import Crop, CvCubicSampler, Ctx, Picture, PillowCanvasFactory, PillowTextRenderer, Theme
from vidkit.fx import ImageLayer, MapPlate, PanTiltReveal


class _FontSource:
    def font(self, size: int, role: str = "title"):
        from PIL import ImageFont
        return ImageFont.load_default()


class TestAlphaOverlayAndMapBorder(unittest.TestCase):
    """Tests for VK-87."""

    def test_vk87_image_layer_transparent_preserves_underlying_canvas_with_sampler(self) -> None:
        ctx = Ctx(Theme(), _FontSource(), None, PillowTextRenderer(), PillowCanvasFactory())
        canvas = ctx.canvas_factory.create((40, 40), (10, 20, 30))
        overlay = Image.new("RGBA", (40, 40), (0, 0, 0, 0))
        overlay.paste((250, 0, 0, 255), (15, 15, 25, 25))
        pic = Picture(overlay, (0, 0, 0))
        layer = ImageLayer(pic, (0.0, 2.0), "VA-24f", sampler=CvCubicSampler(), transparent=True)
        layer.draw(canvas, 0.5, ctx)
        img = canvas.image
        self.assertEqual(img.getpixel((2, 2))[:3], (10, 20, 30))
        self.assertEqual(img.getpixel((20, 20))[:3], (250, 0, 0))

    def test_vk87_pan_tilt_reveal_transparent_preserves_underlying_canvas(self) -> None:
        ctx = Ctx(Theme(), _FontSource(), None, PillowTextRenderer(), PillowCanvasFactory())
        canvas = ctx.canvas_factory.create((40, 40), (10, 20, 30))
        overlay = Image.new("RGBA", (80, 80), (0, 0, 0, 0))
        overlay.paste((0, 200, 0, 255), (30, 30, 50, 50))
        pic = Picture(overlay, (0, 0, 0))
        cam = SimpleNamespace(crop_at=lambda _t: Crop(0.0, 0.0, 80.0))
        layer = PanTiltReveal(pic, cam, CvCubicSampler(), "VA-24f", (0.0, 2.0), transparent=True)
        layer.draw(canvas, 0.5, ctx)
        img = canvas.image
        self.assertEqual(img.getpixel((2, 2))[:3], (10, 20, 30))
        self.assertEqual(img.getpixel((20, 20))[:3], (0, 200, 0))

    def test_vk88_map_plate_accepts_border_colour_and_width(self) -> None:
        plate = MapPlate((0.0, 4.0), (102.0, 110.0, 8.0, 24.0), border_policy="dashed",
                         border_colour=(210, 80, 70), border_width=3.5)
        self.assertEqual(plate._border_colour, (210, 80, 70))
        self.assertEqual(plate._border_width, 3.5)


if __name__ == "__main__":
    unittest.main()
