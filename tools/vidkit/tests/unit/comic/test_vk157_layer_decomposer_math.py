from pathlib import Path
import unittest

from PIL import Image

from vidkit.comic import (
    ComicError,
    LayerRegion,
    MasterFrameMotionLayer,
    MasterFrameSpec,
    PillowLayerDecomposer,
    PolygonPoint,
)
from vidkit.core import Picture, PillowCanvas, Span
from tests.fakes.doubles import make_ctx


def _scene_picture() -> Picture:
    img = Image.new("RGBA", (120, 80), (60, 120, 180, 255))
    img.paste((250, 240, 220, 255), (40, 20, 80, 60))
    return Picture(img, (60, 120, 180))


class TestVk157LayerDecomposerMath(unittest.TestCase):
    def test_vk157_pillow_decomposer_extracts_fg_and_inpaints_bg(self):
        """VK-157: PillowLayerDecomposer separates foreground cutout with clean alpha and inpaints bg plate."""
        base = _scene_picture()
        region = LayerRegion(
            name="bubble",
            polygon=(
                PolygonPoint(40 / 120, 20 / 80),
                PolygonPoint(80 / 120, 20 / 80),
                PolygonPoint(80 / 120, 60 / 80),
                PolygonPoint(40 / 120, 60 / 80),
            ),
            z_order=1,
            motion_kind="pop_in",
        )
        spec = MasterFrameSpec(image_path=Path("master.png"), regions=(region,))
        bg_plate, cutouts = PillowLayerDecomposer().decompose(base, spec, {})
        self.assertEqual(len(cutouts), 1)
        # Cutout is opaque inside region and transparent outside
        self.assertEqual(cutouts[0].image.getpixel((60, 40))[3], 255)
        self.assertEqual(cutouts[0].image.getpixel((5, 5))[3], 0)
        # Background plate inpainted away from pure cream center toward blue background
        r, g, b, _ = bg_plate.image.getpixel((60, 40))
        self.assertLess(r, 200)
        self.assertGreater(b, r)

    def test_vk157_master_frame_motion_is_deterministic_and_reports_bounds(self):
        """VK-157: MasterFrameMotionLayer renders deterministically for breath/bob/parallax and bounds(t) returns Rect | None."""
        layer = MasterFrameMotionLayer(
            _scene_picture(),
            Span(0.0, 4.0),
            motion_kind="breath",
            amplitude_ratio=0.03,
            period_seconds=2.0,
            source="MasterFrame",
        )
        ctx = make_ctx()
        self.assertIsNotNone(layer.bounds(1.0, ctx, (120, 80)))
        self.assertIsNone(layer.bounds(5.0, ctx, (120, 80)))
        c1 = PillowCanvas((120, 80), (0, 0, 0))
        c2 = PillowCanvas((120, 80), (0, 0, 0))
        layer.draw(c1, 0.5, ctx)
        layer.draw(c2, 0.5, ctx)
        self.assertEqual(c1.image.tobytes(), c2.image.tobytes())

        with self.assertRaises(ComicError):
            MasterFrameMotionLayer(_scene_picture(), Span(0.0, 4.0), motion_kind="breath", period_seconds=0.0)
