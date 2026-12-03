import unittest

from PIL import Image

from vidkit.comic import (
    ColorShiftLayer,
    DeadpanHoldLayer,
    ImpactFrameLayer,
    ManpuAnchorSpec,
    ManpuOverlayLayer,
    SpeedLinesLayer,
)
from vidkit.core import Picture, PillowCanvas, Span
from tests.fakes.doubles import make_ctx


class TestVk159ManpuHeadUAnchor(unittest.TestCase):
    def test_vk159_manpu_anchor_math_uses_head_unit_u(self):
        """VK-159: ManpuOverlayLayer places center using head_center_ratio + offset_u * head_height_u_ratio."""
        spec = ManpuAnchorSpec(
            kind="sweat",
            head_center_ratio=(0.5, 0.5),
            head_height_u_ratio=0.25,
            offset_u=(0.8, -0.4),
            size_u=0.4,
        )
        # On 200x100 (aspect 2.0): dy = -0.4 * 0.25 * 100 = -10 -> cy = 40
        # dx = 0.8 * 0.25 / 2.0 * 200 = +20 -> cx = 120; size = 0.4 * 0.25 * 100 = 10px
        manpu = ManpuOverlayLayer(spec, Span(0.0, 2.0))
        rect = manpu.bounds(0.5, make_ctx(), (200, 100))
        self.assertIsNotNone(rect)
        self.assertAlmostEqual((rect.x0 + rect.x1) / 2, 120.0, delta=1.0)
        self.assertAlmostEqual((rect.y0 + rect.y1) / 2, 40.0, delta=1.0)
        c = PillowCanvas((200, 100), (10, 20, 30))
        manpu.draw(c, 0.5, make_ctx())
        self.assertGreater(c.image.getpixel((120, 40))[2], 100)

        pic = Picture(Image.new("RGBA", (20, 20), (120, 200, 255, 255)), (0, 0, 0))
        manpu_img = ManpuOverlayLayer(spec, Span(0.0, 2.0), picture=pic)
        c2 = PillowCanvas((200, 100), (10, 20, 30))
        manpu_img.draw(c2, 0.5, make_ctx())
        self.assertEqual(c2.image.getpixel((120, 40))[:3], (120, 200, 255))

    def test_vk159_signature_fx_layers_and_deadpan_tag(self):
        """VK-159: SpeedLinesLayer, ImpactFrameLayer, ColorShiftLayer and DeadpanHoldLayer render & emit ComicMotionTag."""
        ctx = make_ctx()
        speed = SpeedLinesLayer(Span(0.0, 1.0), center_ratio=(0.5, 0.5))
        impact = ImpactFrameLayer(Span(0.0, 0.2))
        shift = ColorShiftLayer(Span(0.0, 1.0), tint_colour=(255, 160, 190), opacity=0.35)
        deadpan = DeadpanHoldLayer(Span(0.0, 1.0), min_silence_seconds=1.0)

        self.assertTrue(speed.comic_tag().disruptive)
        self.assertTrue(impact.comic_tag().disruptive)
        self.assertTrue(shift.comic_tag().disruptive)
        self.assertEqual(deadpan.comic_tag().role, "deadpan_hold")
        self.assertEqual(deadpan.comic_tag().min_silence_seconds, 1.0)

        for layer in (speed, impact, shift, deadpan):
            c = PillowCanvas((160, 90), (40, 50, 60))
            layer.draw(c, 0.1, ctx)
            self.assertEqual(c.image.size, (160, 90))
