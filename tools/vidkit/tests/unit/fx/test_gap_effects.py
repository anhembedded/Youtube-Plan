"""VK-81: the seven effect gaps found by the preview frames of AMN-13 `gulf-of-tonkin-1964` long/en: night grade (FX-26), a card without a panel (FX-07),
sonar rings (FX-27), flashes on a horizon (FX-25), a loupe on the frame (FX-05), a ring in frame space (FX-24), a cursor on a timeline (FX-15) and a grid
of lit cells (FX-28)."""
from __future__ import annotations

import unittest

from PIL import ImageDraw

from tests.fakes.doubles import make_ctx
from vidkit.core import PillowCanvas, VidkitError
from vidkit.fx import (ArtilleryFlash, CellGrid, DocumentHighlight, HighlightMark, InfoCard, Loupe, NightGrade, SonarRings, Timeline)
from vidkit.project.impl.layer_factories import standard_layer_registry
from vidkit.project.impl.scene_file_reader import parse_layer_spec
from vidkit.project.models.video_build import SceneScope

SIZE = (320, 180)


class _Moments:
    def at(self, scene, x):
        return 1.0 if isinstance(x, dict) else float(x)


def scope() -> SceneScope:
    return SceneScope("SC-1", "", 6.0, SIZE, {}, {}, None, None, None, _Moments())


def make(spec: dict):
    return standard_layer_registry().get(spec["fx"])().make(parse_layer_spec(spec), scope())


def canvas(colour=(10, 10, 10)) -> PillowCanvas:
    return PillowCanvas(SIZE, colour)


def lum(px) -> float:
    return 0.299 * px[0] + 0.587 * px[1] + 0.114 * px[2]


class TestNightGrade(unittest.TestCase):
    """VK-81."""

    def test_vk81_grade_darkens_desaturates_and_cools_a_picture(self):
        ctx, c = make_ctx(), canvas((200, 120, 60))
        NightGrade((0.0, 4.0)).draw(c, 2.0, ctx)
        r, g, b, _ = c.image.getpixel((5, 5))
        self.assertLess(lum((r, g, b)), lum((200, 120, 60)) * 0.7)
        self.assertLess(max(r, g, b) - min(r, g, b), 200 - 60)
        self.assertGreater(b / max(r, 1), 60 / 200)

    def test_vk81_grade_is_off_outside_its_span_and_fades_in(self):
        ctx = make_ctx()
        before, mid, full = canvas((200, 120, 60)), canvas((200, 120, 60)), canvas((200, 120, 60))
        layer = NightGrade((1.0, 4.0), edge=1.0)
        layer.draw(before, 0.5, ctx)
        layer.draw(mid, 1.5, ctx)
        layer.draw(full, 2.5, ctx)
        self.assertEqual(before.image.getpixel((1, 1)), (200, 120, 60, 255))
        self.assertGreater(lum(mid.image.getpixel((1, 1))), lum(full.image.getpixel((1, 1))))
        self.assertLess(lum(mid.image.getpixel((1, 1))), lum((200, 120, 60)))

    def test_vk81_grade_rejects_values_outside_zero_to_one(self):
        for kw in ({"darken": 1.2}, {"desaturate": -0.1}, {"tint_strength": 2.0}):
            with self.assertRaises(VidkitError):
                NightGrade((0.0, 2.0), **kw)

    def test_vk81_factory_builds_a_grade_from_a_scene_entry(self):
        layer = make({"fx": "FX-26", "span": [0, 4], "darken": 0.4})
        self.assertIsInstance(layer, NightGrade)


class TestPanelessCard(unittest.TestCase):
    """VK-81."""

    def test_vk81_card_without_panel_draws_no_paper_and_keeps_its_text(self):
        ctx = make_ctx()
        plain, bare = canvas(), canvas()
        InfoCard(["4"], (0.0, 4.0), y=0.5, size=200).draw(plain, 2.0, ctx)
        InfoCard(["4"], (0.0, 4.0), y=0.5, size=200, panel=False).draw(bare, 2.0, ctx)
        w, h = SIZE
        self.assertNotEqual(plain.image.getpixel((w // 2 - 30, h // 2 + 40)), (10, 10, 10, 255))
        corner = [bare.image.getpixel(p) for p in ((w // 2 - 120, h // 2 - 60), (w // 2 + 120, h // 2 + 60), (w // 2 - 120, h // 2 + 60))]
        self.assertTrue(all(px == (10, 10, 10, 255) for px in corner), corner)
        self.assertNotEqual(bare.image.tobytes(), canvas().image.tobytes())

    def test_vk81_faint_text_stays_faint_without_a_panel(self):
        ctx, faint, full = make_ctx(), canvas(), canvas()
        InfoCard(["4"], (0.0, 4.0), y=0.5, size=200, panel=False, opacity=0.35).draw(faint, 2.0, ctx)
        InfoCard(["4"], (0.0, 4.0), y=0.5, size=200, panel=False).draw(full, 2.0, ctx)
        self.assertLess(faint.image.convert("L").getextrema()[1], full.image.convert("L").getextrema()[1])

    def test_vk81_factory_passes_panel_false(self):
        layer = make({"fx": "FX-07", "span": [0, 4], "lines": ["4"], "panel": False})
        c = canvas()
        layer.draw(c, 2.0, make_ctx())
        self.assertEqual(c.image.getpixel((8, 8)), (10, 10, 10, 255))


class TestSonarRings(unittest.TestCase):
    """VK-81."""

    def test_vk81_rings_expand_and_fade_with_time(self):
        layer = SonarRings((0.0, 6.0), rings=1, period=2.0, max_radius=0.4)
        (r1, a1), (r2, a2) = layer.ring_state(0.5)[0], layer.ring_state(1.5)[0]
        self.assertLess(r1, r2)
        self.assertGreater(a1, a2)
        self.assertEqual(layer.ring_state(7.0), [])

    def test_vk81_ring_is_drawn_on_a_card_without_a_picture_and_leaves_the_centre(self):
        ctx, c = make_ctx(), canvas()
        layer = SonarRings((0.0, 6.0), rings=1, period=2.0, max_radius=0.4, center=(0.5, 0.5), edge=0.2)
        layer.draw(c, 1.0, ctx)
        radius = layer.ring_state(1.0)[0][0] * SIZE[0]
        self.assertNotEqual(c.image.getpixel((round(SIZE[0] / 2 + radius), SIZE[1] // 2)), (10, 10, 10, 255))
        self.assertEqual(c.image.getpixel((SIZE[0] // 2, SIZE[1] // 2)), (10, 10, 10, 255))

    def test_vk81_rings_reject_bad_numbers_and_factory_builds_them(self):
        for kw in ({"rings": 0}, {"period": 0.0}, {"max_radius": 0.0}):
            with self.assertRaises(VidkitError):
                SonarRings((0.0, 3.0), **kw)
        self.assertIsInstance(make({"fx": "FX-27", "span": [0, 5], "rings": 3}), SonarRings)


class TestHorizonFlash(unittest.TestCase):
    """VK-81."""

    def test_vk81_flash_on_a_horizon_is_small_and_not_screen_wide(self):
        ctx = make_ctx()
        layer = ArtilleryFlash([1.0], (0.0, 3.0), peak=1.0, decay=0.5, horizon=0.6, spots=[0.25, 0.75], salvo=1, size=0.08)
        lit, quiet = canvas(), canvas()
        layer.draw(lit, 1.0, ctx)
        layer.draw(quiet, 0.4, ctx)
        x, y = round(SIZE[0] * 0.25), round(SIZE[1] * 0.6)
        self.assertGreater(lum(lit.image.getpixel((x, y))), lum((10, 10, 10)) + 40)
        self.assertEqual(lit.image.getpixel((round(SIZE[0] * 0.75), y)), (10, 10, 10, 255))
        self.assertEqual(lit.image.getpixel((SIZE[0] // 2, round(SIZE[1] * 0.1))), (10, 10, 10, 255))

    def test_vk81_flash_on_a_horizon_is_labelled_as_an_illustration_all_the_time(self):
        layer = ArtilleryFlash([2.5], (0.0, 3.0), horizon=0.6)
        quiet, none = canvas(), canvas()
        layer.draw(quiet, 1.0, make_ctx())
        self.assertNotEqual(quiet.image.tobytes(), none.image.tobytes())
        self.assertIn("illustration", layer.label.lower())

    def test_vk81_a_horizon_flash_cannot_lose_its_label(self):
        with self.assertRaises(VidkitError):
            ArtilleryFlash([1.0], (0.0, 3.0), horizon=0.6, label="")
        with self.assertRaises(VidkitError):
            ArtilleryFlash([1.0], (0.0, 3.0), horizon=1.4)

    def test_vk81_factory_reads_the_horizon_keys(self):
        layer = make({"fx": "FX-25", "span": [0, 4], "bursts": [1.0, 2.0], "horizon": 0.55, "spots": [0.3, 0.6], "label": "Illustration of gunfire flashes, not footage"})
        self.assertEqual(layer.label, "Illustration of gunfire flashes, not footage")


class TestFrameLoupe(unittest.TestCase):
    """VK-81."""

    def test_vk81_loupe_magnifies_what_the_frame_shows_without_a_picture(self):
        ctx = make_ctx()

        def painted(layer_on: bool):
            c = canvas()
            ImageDraw.Draw(c.image).rectangle((120, 60, 140, 80), fill=(220, 30, 30, 255))
            if layer_on:
                Loupe(None, None, None, (0.35, 0.3, 0.45, 0.5), (0.0, 4.0), size=0.4, anchor=(0.8, 0.5), zoom_in=0.01).draw(c, 2.0, ctx)
            return c

        base, with_loupe = painted(False), painted(True)
        self.assertEqual(base.image.getpixel((SIZE[0] * 4 // 5, SIZE[1] // 2)), (10, 10, 10, 255))
        r, g, b, _ = with_loupe.image.getpixel((SIZE[0] * 4 // 5, SIZE[1] // 2 + 14))
        self.assertGreater(r, 150)
        self.assertLess(g, 100)

    def test_vk81_loupe_on_the_frame_can_slide_to_a_second_box(self):
        ctx = make_ctx()
        layer = Loupe(None, None, None, (0.1, 0.1, 0.2, 0.2), (0.0, 4.0), to_box=(0.6, 0.6, 0.7, 0.7))
        self.assertLess(layer.frame_centre(0.2, SIZE)[0], layer.frame_centre(3.5, SIZE)[0])
        c = canvas()
        layer.draw(c, 2.0, ctx)

    def test_vk81_loupe_on_the_frame_checks_its_box(self):
        with self.assertRaises(VidkitError):
            Loupe(None, None, None, (0.1, 0.1, 1.5, 0.2), (0.0, 4.0))

    def test_vk81_factory_makes_a_frame_loupe_when_there_is_no_picture(self):
        layer = make({"fx": "FX-05", "span": [0, 4], "box": [0.2, 0.2, 0.3, 0.3], "anchor": [0.7, 0.5]})
        self.assertIsInstance(layer, Loupe)
        layer.draw(canvas(), 2.0, make_ctx())


class TestFrameRing(unittest.TestCase):
    """VK-81."""

    def test_vk81_ring_mark_outlines_a_spot_of_the_frame_without_a_camera(self):
        ctx, c = make_ctx(), canvas()
        layer = DocumentHighlight(None, [HighlightMark((0.4, 0.4, 0.6, 0.7), start=0.2, kind="ring", grow=0.2)], (0.0, 4.0))
        layer.draw(c, 2.0, ctx)
        w, h = SIZE
        self.assertNotEqual(c.image.getpixel((round(w * 0.5), round(h * 0.4))), (10, 10, 10, 255))
        self.assertEqual(c.image.getpixel((round(w * 0.5), round(h * 0.55))), (10, 10, 10, 255))
        before = canvas()
        layer.draw(before, 0.1, ctx)
        self.assertEqual(before.image.tobytes(), canvas().image.tobytes())

    def test_vk81_factory_builds_a_cameraless_ring(self):
        layer = make({"fx": "FX-24", "span": [0, 4], "marks": [{"box": [0.4, 0.4, 0.6, 0.7], "start": 0.5, "kind": "ring"}]})
        self.assertIsInstance(layer, DocumentHighlight)


class TestTimelineCursor(unittest.TestCase):
    """VK-81."""

    ENTRIES = [("Aug 4 night", "ships fire"), ("Aug 4", "cable"), ("Aug 5", "strike")]

    def test_vk81_cursor_runs_along_the_line_and_lights_each_mark_it_passes(self):
        ctx = make_ctx()
        layer = Timeline(self.ENTRIES, (0.0, 8.0), cursor=(2.0, 6.0), grow=0.5)
        a, b, c = canvas(), canvas(), canvas()
        layer.draw(a, 2.5, ctx)
        layer.draw(b, 4.0, ctx)
        layer.draw(c, 7.0, ctx)
        self.assertNotEqual(a.image.tobytes(), b.image.tobytes())
        self.assertNotEqual(b.image.tobytes(), c.image.tobytes())
        self.assertLess(layer.cursor_at(2.5), layer.cursor_at(4.0))
        self.assertEqual(layer.cursor_at(1.0), 0.0)
        self.assertEqual(layer.cursor_at(7.0), 1.0)

    def test_vk81_a_cursor_timeline_is_not_static_while_the_cursor_runs(self):
        layer = Timeline(self.ENTRIES, (0.0, 8.0), cursor=(2.0, 6.0), grow=0.5)
        for s in layer.static_spans:
            self.assertFalse(s.start < 6.0 and s.end > 2.0, s)

    def test_vk81_cursor_must_run_forward(self):
        with self.assertRaises(VidkitError):
            Timeline(self.ENTRIES, (0.0, 8.0), cursor=(5.0, 3.0))

    def test_vk81_factory_reads_cursor(self):
        layer = make({"fx": "FX-15", "span": [0, 8], "entries": [["a", "b"], ["c", "d"]], "cursor": [2, 5]})
        self.assertEqual(layer.cursor_at(5.0), 1.0)


class TestCellGrid(unittest.TestCase):
    """VK-81."""

    def test_vk81_fifty_nine_cells_six_lit_one_after_another(self):
        ctx = make_ctx()
        layer = CellGrid((0.0, 10.0), total=59, lit=6, first=2.0, step=1.0)
        self.assertEqual(len(layer.cell_boxes(SIZE)), 59)
        self.assertEqual(len(layer.lit_indexes()), 6)
        self.assertEqual(layer.lit_count(1.0), 0)
        self.assertEqual(layer.lit_count(2.5), 1)
        self.assertEqual(layer.lit_count(9.0), 6)
        early, late = canvas(), canvas()
        layer.draw(early, 1.0, ctx)
        layer.draw(late, 9.0, ctx)
        i = layer.lit_indexes()[0]
        x0, y0, x1, y1 = layer.cell_boxes(SIZE)[i]
        centre = (round((x0 + x1) / 2), round((y0 + y1) / 2))
        self.assertGreater(lum(late.image.getpixel(centre)), lum(early.image.getpixel(centre)) + 30)

    def test_vk81_cells_stay_inside_the_frame_and_do_not_overlap(self):
        boxes = CellGrid((0.0, 4.0), total=59, lit=6).cell_boxes(SIZE)
        for x0, y0, x1, y1 in boxes:
            self.assertTrue(0 <= x0 < x1 <= SIZE[0] and 0 <= y0 < y1 <= SIZE[1])
        self.assertEqual(len({(round(b[0]), round(b[1])) for b in boxes}), 59)

    def test_vk81_lit_can_be_named_cells(self):
        layer = CellGrid((0.0, 4.0), total=10, lit=[1, 4, 7], first=0.5, step=0.5)
        self.assertEqual(layer.lit_indexes(), (1, 4, 7))

    def test_vk81_grid_rejects_impossible_cells(self):
        for kw in ({"total": 0}, {"total": 5, "lit": 9}, {"total": 5, "lit": [7]}, {"total": 5, "lit": 2, "step": 0.0}):
            with self.assertRaises(VidkitError):
                CellGrid((0.0, 4.0), **{"lit": 1, **kw})

    def test_vk81_factory_builds_a_grid(self):
        layer = make({"fx": "FX-28", "span": [0, 9], "total": 59, "lit": 6, "first": 1, "step": 0.8})
        self.assertIsInstance(layer, CellGrid)
        self.assertEqual(layer.lit_count(9.0), 6)


class TestGapEdges(unittest.TestCase):
    """VK-81: edge cases found by the review."""

    def test_vk81_loupe_at_the_frame_edge_has_no_empty_corner(self):
        c = canvas((90, 90, 90))
        Loupe(None, None, None, (0.0, 0.0, 0.1, 0.1), (0.0, 4.0), size=0.4, anchor=(0.7, 0.6), zoom_in=0.01).draw(c, 2.0, make_ctx())
        self.assertEqual(c.image.getpixel((round(SIZE[0] * 0.7) - 40, round(SIZE[1] * 0.6) - 30))[:3], (90, 90, 90))

    def test_vk81_horizon_label_stays_inside_the_frame(self):
        c = canvas()
        ArtilleryFlash([2.5], (0.0, 3.0), horizon=0.98).draw(c, 1.0, make_ctx())
        self.assertNotEqual(c.image.tobytes(), canvas().image.tobytes())

    def test_vk81_ring_marks_without_a_camera_must_be_fractions(self):
        with self.assertRaises(VidkitError):
            DocumentHighlight(None, [HighlightMark((100, 200, 300, 400), kind="ring")], (0.0, 3.0))

    def test_vk81_night_grade_checks_the_tint(self):
        for tint in ((1, 2), (300, 0, 0)):
            with self.assertRaises(VidkitError):
                NightGrade((0.0, 2.0), tint=tint)
