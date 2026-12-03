import unittest

from PIL import Image

from vidkit.comic import (
    ComicError,
    DiagonalSplitLayer,
    InsetPanelLayer,
    PanelBreakingLayer,
    PanelSpec,
    PolygonPanelLayout,
    PolygonPoint,
)
from vidkit.core import Picture, PillowCanvas, Span
from tests.fakes.doubles import make_ctx


def _solid_picture(w: int = 160, h: int = 90, rgba: tuple[int, int, int, int] = (200, 120, 60, 255)) -> Picture:
    return Picture(Image.new("RGBA", (w, h), rgba), (20, 20, 20))


class TestVk156PanelGeometry(unittest.TestCase):
    def test_vk156_polygon_panel_layout_clips_alpha_and_rejects_bad_polygon(self):
        """VK-156: PolygonPanelLayout clips cleanly to normalized polygon and raises ComicError when < 3 points."""
        with self.assertRaises(ComicError):
            PanelSpec(kind="inset", polygon=(PolygonPoint(0.0, 0.0), PolygonPoint(1.0, 0.0)))

        spec = PanelSpec(
            kind="inset",
            polygon=(
                PolygonPoint(0.25, 0.25),
                PolygonPoint(0.75, 0.25),
                PolygonPoint(0.75, 0.75),
                PolygonPoint(0.25, 0.75),
            ),
            border_width_ratio=0.01,
            border_colour=(255, 255, 255),
        )
        layer = PolygonPanelLayout(_solid_picture(), spec, Span(0.0, 2.0), source="MasterFrame")
        canvas = PillowCanvas((160, 90), (0, 0, 0))
        layer.draw(canvas, 0.5, make_ctx())
        # Outside polygon stays background black; inside polygon has warm fill
        self.assertEqual(canvas.image.getpixel((5, 5))[:3], (0, 0, 0))
        self.assertEqual(canvas.image.getpixel((80, 45))[:3], (200, 120, 60))

    def test_vk156_diagonal_split_inset_and_panel_breaking_slide_and_pop(self):
        """VK-156: DiagonalSplitLayer, InsetPanelLayer and PanelBreakingLayer render deterministically."""
        left_pic = _solid_picture(rgba=(40, 100, 180, 255))
        right_pic = _solid_picture(rgba=(220, 80, 40, 255))
        diag = DiagonalSplitLayer(left_pic, right_pic, split_top_x=0.65, split_bottom_x=0.35, span=Span(0.0, 2.0), source="S2")
        c1 = PillowCanvas((160, 90), (0, 0, 0))
        diag.draw(c1, 1.0, make_ctx())
        self.assertEqual(c1.image.getpixel((10, 45))[:3], (40, 100, 180))
        self.assertEqual(c1.image.getpixel((150, 45))[:3], (220, 80, 40))

        inset_spec = PanelSpec(
            kind="inset",
            polygon=(PolygonPoint(0.5, 0.1), PolygonPoint(0.95, 0.1), PolygonPoint(0.95, 0.9), PolygonPoint(0.5, 0.9)),
            enter_offset=(0.3, 0.0),
            enter_seconds=0.5,
        )
        inset = InsetPanelLayer(right_pic, inset_spec, Span(0.0, 2.0), source="S2")
        c2 = PillowCanvas((160, 90), (0, 0, 0))
        inset.draw(c2, 1.0, make_ctx())
        self.assertEqual(c2.image.getpixel((120, 45))[:3], (220, 80, 40))

        fg_cutout = _solid_picture(rgba=(255, 0, 128, 0))
        fg_cutout.image.paste((255, 0, 128, 255), (60, 10, 100, 80))
        pb = PanelBreakingLayer(inset, fg_cutout, Span(0.0, 2.0), source="S2")
        c3 = PillowCanvas((160, 90), (0, 0, 0))
        pb.draw(c3, 1.0, make_ctx())
        self.assertEqual(c3.image.getpixel((70, 20))[:3], (255, 0, 128))
