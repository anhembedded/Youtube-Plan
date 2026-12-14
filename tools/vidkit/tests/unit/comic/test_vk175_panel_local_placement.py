import unittest

from PIL import Image, ImageDraw

from vidkit.comic import ComicError, InsetPanelLayer, PanelSpec, PolygonPoint
from vidkit.core import Picture, PillowCanvas, Span
from tests.fakes.doubles import make_ctx

SIZE = (320, 180)


def _art() -> Picture:
    """Grey plate with a red dot at the centre; the dot is the subject (`focal` 0.5, 0.5)."""
    img = Image.new("RGBA", (640, 360), (200, 200, 200, 255))
    ImageDraw.Draw(img).ellipse([300, 160, 340, 200], fill=(220, 40, 40, 255))
    return Picture(img, (20, 20, 20))


def _rect(x0: float, y0: float, x1: float, y1: float) -> tuple[PolygonPoint, ...]:
    return (PolygonPoint(x0, y0), PolygonPoint(x1, y0), PolygonPoint(x1, y1), PolygonPoint(x0, y1))


def _spec(**kw) -> PanelSpec:
    return PanelSpec(kind="inset", polygon=_rect(0.55, 0.1, 0.95, 0.5), border_width_ratio=0.0, **kw)


def _render(layer: InsetPanelLayer, t: float) -> Image.Image:
    canvas = PillowCanvas(SIZE, (0, 0, 0))
    layer.draw(canvas, t, make_ctx())
    return canvas.image.convert("RGB")


def _red_area(layer: InsetPanelLayer, t: float) -> int:
    img = _render(layer, t)
    return sum(1 for y in range(SIZE[1]) for x in range(SIZE[0]) if img.getpixel((x, y))[0] > 180 and img.getpixel((x, y))[1] < 90)


def _red_centre(layer: InsetPanelLayer, t: float) -> tuple[float, float] | None:
    img = _render(layer, t)
    pts = [(x, y) for y in range(SIZE[1]) for x in range(SIZE[0]) if img.getpixel((x, y))[0] > 180 and img.getpixel((x, y))[1] < 90]
    if not pts:
        return None
    return sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)


class TestVk175PanelLocalPlacement(unittest.TestCase):
    def test_vk175_panel_placement_keeps_subject_at_panel_centre_while_moving(self):
        """VK-175: with `placement: panel` the focal subject stays at the panel centre at start, middle and end of a slide-in."""
        layer = InsetPanelLayer(_art(), _spec(placement="panel", enter_seconds=1.0, enter_offset=(0.2, 0.0)), Span(0.0, 2.0))
        for t in (0.05, 0.5, 1.5):
            poly = layer.panel_polygon(t, SIZE)
            cx = sum(p[0] for p in poly) / 4
            cy = sum(p[1] for p in poly) / 4
            red = _red_centre(layer, t)
            self.assertIsNotNone(red, t)
            self.assertAlmostEqual(red[0], cx, delta=1.5)
            self.assertAlmostEqual(red[1], cy, delta=1.5)

    def test_vk175_canvas_placement_is_default_and_pixel_exact_legacy(self):
        """VK-175, regression EPIC-044A: the default keeps the canvas-registered crop (subject at canvas centre, outside this panel)."""
        layer = InsetPanelLayer(_art(), _spec(enter_seconds=1.0, enter_offset=(0.2, 0.0)), Span(0.0, 2.0))
        self.assertEqual(layer._spec.placement, "canvas")
        self.assertIsNone(_red_centre(layer, 1.5))

    def test_vk175_focal_and_zoom_move_the_subject_and_keep_aspect(self):
        """VK-175: `zoom` enlarges the subject; a `focal` off the dot moves it away from the panel centre."""
        base = InsetPanelLayer(_art(), _spec(placement="panel"), Span(0.0, 1.0))
        zoomed = InsetPanelLayer(_art(), _spec(placement="panel", zoom=2.0), Span(0.0, 1.0))
        self.assertGreater(_red_area(zoomed, 0.5), _red_area(base, 0.5) * 3)
        off = InsetPanelLayer(_art(), _spec(placement="panel", focal=(0.4, 0.5), zoom=2.0), Span(0.0, 1.0))
        poly = off.panel_polygon(0.5, SIZE)
        cx = sum(p[0] for p in poly) / 4
        red = _red_centre(off, 0.5)
        self.assertGreater(red[0], cx + 5)

    def test_vk175_bad_keys_raise_comic_error_with_fix(self):
        """VK-175: unknown placement, focal outside 0..1 and zoom below 1 are errors that say how to fix them."""
        for kw in ({"placement": "wall"}, {"focal": (1.5, 0.5)}, {"zoom": 0.5}):
            with self.assertRaises(ComicError) as ctx:
                _spec(**kw)
            self.assertTrue(ctx.exception.fix)


    def test_regression_vk175_cover_crop_never_has_a_negative_box_offset(self):
        """VK-175, incident of the EPIC-044E clean-checkout build (2026-12-09): float rounding of the cover scale gave a box offset of -1e-13 on a 1920x1080 plate (e.g. a 176x97 panel mid-slide) and the render failed with `box offset can't be negative`."""
        from vidkit.comic.impl.panel_content import view_box
        for w in range(100, 700):
            for h in (97, 101, 150, 173):
                left, top, right, bottom = view_box(1920, 1080, w, h, (0.5, 0.5), 1.0)
                self.assertGreaterEqual(left, 0.0)
                self.assertGreaterEqual(top, 0.0)
                self.assertLessEqual(right, 1920.0 + 1e-9)
                self.assertLessEqual(bottom, 1080.0 + 1e-9)


    def test_vk175_huge_or_off_canvas_panel_costs_no_more_than_the_canvas(self):
        """VK-175 (review of EPIC-044): a 110000 px wide panel, or one far off the canvas, is cropped to the visible part and draws without exhausting memory."""
        from vidkit.comic.impl.panel_content import fit_panel_content
        img = Image.new("RGBA", (640, 360), (10, 20, 30, 255))
        big = ((-50000.0, -50000.0), (60000.0, -50000.0), (60000.0, 60000.0), (-50000.0, 60000.0))
        crop, corner = fit_panel_content(img, big, (0.5, 0.5), 1.0, SIZE)
        self.assertEqual((crop.size, corner), (SIZE, (0, 0)))
        self.assertIsNone(fit_panel_content(img, ((900.0, 900.0), (1000.0, 900.0), (1000.0, 1000.0), (900.0, 1000.0)), (0.5, 0.5), 1.0, SIZE))

    def test_vk175_partly_visible_crop_matches_the_same_part_of_the_full_crop(self):
        """VK-175: a panel hanging off the left edge is cropped from the canvas edge, at the top row of the box."""
        from vidkit.comic.impl.panel_content import fit_panel_content
        img = _art().image
        poly = ((-40.0, 20.0), (200.0, 20.0), (200.0, 140.0), (-40.0, 140.0))
        part, corner = fit_panel_content(img, poly, (0.5, 0.5), 1.0, SIZE)
        self.assertEqual(corner, (0, 20))
        self.assertEqual(part.size, (200, 120))


class TestVk176PanelOpenCollapse(unittest.TestCase):
    def test_vk176_enter_scale_opens_from_small_and_exit_collapses(self):
        """VK-176: the panel opens from `enter_scale`, holds at full size, then collapses over `exit_seconds` towards `exit_scale` and `exit_offset`."""
        layer = InsetPanelLayer(_art(), _spec(placement="panel", enter_seconds=1.0, enter_scale=0.3, exit_seconds=1.0, exit_scale=0.4, exit_offset=(0.1, 0.0)), Span(0.0, 4.0))
        width = lambda t: (lambda p: max(q[0] for q in p) - min(q[0] for q in p))(layer.panel_polygon(t, SIZE))
        full = 0.4 * SIZE[0]
        self.assertAlmostEqual(width(0.0), full * 0.3, delta=0.5)
        self.assertAlmostEqual(width(2.0), full, delta=0.5)
        self.assertAlmostEqual(width(4.0), full * 0.4, delta=0.5)
        self.assertLess(width(3.5), full)
        self.assertGreater(width(3.5), full * 0.4)
        start = layer.panel_polygon(2.0, SIZE)[0][0]
        self.assertAlmostEqual(layer.panel_polygon(4.0, SIZE)[0][0] - start, 0.1 * SIZE[0] + (full - full * 0.4) / 2, delta=0.5)

    def test_vk176_defaults_do_not_change_the_legacy_polygon(self):
        """VK-176: with no new key the polygon is exactly the one `enter_offset` gave before."""
        layer = InsetPanelLayer(_art(), _spec(enter_seconds=1.0, enter_offset=(0.2, 0.0)), Span(0.0, 2.0))
        self.assertEqual(layer.panel_polygon(0.0, SIZE)[0], (0.55 * 320 + 0.2 * 320, 0.1 * 180))
        self.assertEqual(layer.panel_polygon(1.5, SIZE)[0], (0.55 * 320, 0.1 * 180))

    def test_vk176_enter_and_exit_must_fit_the_layer_span(self):
        """VK-176 (review of EPIC-044): `exit_seconds` longer than the span, or `enter_seconds + exit_seconds` longer than it, is a ComicError with a fix, so enter and exit never overlap."""
        with self.assertRaises(ComicError) as ctx:
            InsetPanelLayer(_art(), _spec(exit_seconds=2.0), Span(0.0, 1.0))
        self.assertTrue(ctx.exception.fix)
        with self.assertRaises(ComicError):
            InsetPanelLayer(_art(), _spec(enter_seconds=0.7, exit_seconds=0.5), Span(0.0, 1.0))
        InsetPanelLayer(_art(), _spec(enter_seconds=0.5, exit_seconds=0.5), Span(0.0, 1.0))
        InsetPanelLayer(_art(), _spec(enter_seconds=3.0), Span(0.0, 1.0))

    def test_vk176_bad_scale_raises_comic_error(self):
        """VK-176: a scale at or below zero and a negative `exit_seconds` are errors."""
        for kw in ({"enter_scale": 0.0}, {"exit_scale": -1.0}, {"exit_seconds": -1.0}):
            with self.assertRaises(ComicError):
                _spec(**kw)
