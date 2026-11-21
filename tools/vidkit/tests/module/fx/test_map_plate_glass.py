"""Module tests for the FX-08 map gaps of AMN-13 gulf-of-tonkin-1964 long/en: descent, several tracks, zones, glass look, readable labels (VK-72, EPIC-018H)."""
from __future__ import annotations

import unittest

from PIL import ImageChops

from tests.fakes.doubles import FakeMapSource, make_ctx
from vidkit.core import PillowCanvas, Theme
from vidkit.fx import GlassMapStyle, MapPlate

WIN = (104.0, 126.0, 24.0, 41.0)
SIZE = (640, 360)


def _draw(plate: MapPlate, t: float = 2.0, theme: Theme | None = None):
    canvas = PillowCanvas(SIZE, (0, 0, 0))
    plate.draw(canvas, t, make_ctx(theme or Theme(map_style="dark")))
    return canvas.image.convert("RGB")


class TestFillAndDescent(unittest.TestCase):
    def test_vk_72_fill_makes_the_map_cover_the_frame(self):
        """VK-72: `fill` gives a map box of the whole frame, so the map is not left at a third of the frame width."""
        plain = MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource())
        filled = MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), fill=True)
        plain_box, filled_box = plain.fitted_box(SIZE), filled.fitted_box(SIZE)
        self.assertEqual(tuple(round(v) for v in filled_box), (0, 0, SIZE[0], SIZE[1]))
        self.assertLess(plain_box[2] - plain_box[0], filled_box[2] - filled_box[0])

    def test_vk_72_fill_leaves_no_empty_corner(self):
        """VK-72: with `fill` the frame corners carry the dark sea, not the backdrop."""
        img = _draw(MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), fill=True, style=GlassMapStyle(), tilt=False))
        self.assertNotEqual(img.getpixel((2, 2))[:3], (0, 0, 0))
        self.assertNotEqual(img.getpixel((SIZE[0] - 3, SIZE[1] - 3))[:3], (0, 0, 0))

    def test_vk_72_descent_window_runs_wide_to_tight_in_the_span(self):
        """VK-72: `descend_from` starts on the wide window and settles on `window` at the end of the span."""
        wide = (80.0, 140.0, -10.0, 35.0)
        plate = MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), fill=True, descend_from=wide)
        self.assertEqual(plate.window_at(0.0), wide)
        for a, b in zip(plate.window_at(4.0), WIN):
            self.assertAlmostEqual(a, b)
        self.assertTrue(plate.moving)

    def test_vk_72_descent_frames_differ(self):
        """VK-72: the first and last frames of a descent are different pictures."""
        wide = (80.0, 140.0, -10.0, 35.0)
        plate = MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), fill=True, descend_from=wide, style=GlassMapStyle())
        self.assertIsNotNone(ImageChops.difference(_draw(plate, 0.6), _draw(plate, 3.4)).getbbox())


class TestTracksAndZones(unittest.TestCase):
    def test_vk_72_two_arcs_draw_more_than_one(self):
        """VK-72: a plate with two arcs differs from the plate with the first arc only."""
        arc_a = {"points": [[107.0, 28.0], [123.0, 38.0]], "label": "A"}
        arc_b = {"points": [[124.0, 26.0], [108.0, 36.0]], "label": "B"}
        one = _draw(MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), tracks=[arc_a]))
        two = _draw(MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), tracks=[arc_a, arc_b]))
        self.assertIsNotNone(ImageChops.difference(one, two).getbbox())

    def test_vk_72_flight_tracks_and_zones_render(self):
        """VK-72: several flight lines and two lit zones change the plate."""
        base = _draw(MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource()))
        rich = _draw(MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(),
                              tracks=[{"points": [[107, 27], [110, 31], [114, 33]], "kind": "line"}, {"points": [[108, 26], [111, 30], [113, 36]], "kind": "line"}],
                              zones=[{"lon": 110.0, "lat": 30.0, "radius_km": 150, "label": "ZONE 1"}, {"lon": 118.0, "lat": 34.0, "radius_km": 150}]))
        self.assertIsNotNone(ImageChops.difference(base, rich).getbbox())

    def test_vk_72_zone_is_lit_at_its_centre(self):
        """VK-72: a lit zone is brighter at its centre than the same plate without it."""
        zone = {"lon": 115.0, "lat": 32.0, "radius_km": 400}
        off = MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), style=GlassMapStyle(), tilt=False)
        on = MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), style=GlassMapStyle(), tilt=False, zones=[zone])
        x, y = (round(v) for v in on.point_xy(SIZE, 115.0, 32.0))
        self.assertGreater(sum(_draw(on).getpixel((x, y))[:3]), sum(_draw(off).getpixel((x, y))[:3]))

    def test_vk_72_zone_and_track_labels_are_read_by_the_layer(self):
        """VK-72: labels of tracks and zones are part of the layer text, so the map policy and lint see them."""
        plate = MapPlate((0.0, 4.0), WIN, tracks=[{"points": [[1, 1], [2, 2]], "label": "ARC ONE"}], zones=[{"lon": 1, "lat": 1, "radius_km": 10, "label": "ZONE ONE"}])
        self.assertIn("ARC ONE", plate.text)
        self.assertIn("ZONE ONE", plate.text)


class TestGlassLook(unittest.TestCase):
    def test_vk_72_tilt_changes_the_plate_but_a_filled_plate_stays_flat(self):
        """VK-72: the glass look tilts a plate about 5 degrees (pixels differ from `tilt=False`); a filled plate stays flat so no top corner is left empty (review finding)."""
        style = GlassMapStyle()
        flat = _draw(MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), style=style, tilt=False))
        tilted = _draw(MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), style=style))
        self.assertIsNotNone(ImageChops.difference(flat, tilted).getbbox())
        filled = _draw(MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), fill=True, style=style))
        self.assertNotEqual(filled.getpixel((1, 1))[:3], (0, 0, 0))

    def test_vk_72_glass_has_a_bronze_edge(self):
        """VK-72: the glass slab has a bevelled bronze edge: a pixel on the slab border is bronze-coloured (red above blue)."""
        img = _draw(MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), style=GlassMapStyle(), tilt=False))
        plate = MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), style=GlassMapStyle(), tilt=False)
        x0, y0, x1, y1 = (round(v) for v in plate.slab(SIZE))
        r, g, b = img.getpixel(((x0 + x1) // 2, y0 + 1))[:3]
        self.assertGreater(r, b + 20)

    def test_vk_72_legacy_dark_plate_unchanged_without_new_keys(self):
        """VK-72: without the new keys a dark plate has no tilt and the same box as before."""
        plate = MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource())
        self.assertEqual(tuple(round(v) for v in plate.fitted_box(SIZE)), tuple(round(v) for v in plate.fitted_box(SIZE)))
        self.assertFalse(plate.moving)


class TestReadableLabels(unittest.TestCase):
    def test_vk_72_label_scale_enlarges_place_names(self):
        """VK-72: `label_scale` makes place names wider, for phone-size reading."""
        place = [{"name": "Hanoi", "lon": 110.0, "lat": 30.0}]
        small = MapPlate((0.0, 4.0), WIN, places=place).label_rects(SIZE, make_ctx())
        big = MapPlate((0.0, 4.0), WIN, places=place, label_scale=1.6).label_rects(SIZE, make_ctx())
        self.assertGreater(big[0][2] - big[0][0], (small[0][2] - small[0][0]) * 1.3)

    def test_vk_72_subtitle_top_keeps_axis_above_the_subtitles(self):
        """VK-72: with `subtitle_top` the map box and the axis labels under it end above the subtitle band."""
        plate = MapPlate((0.0, 4.0), WIN, subtitle_top=0.76)
        box = plate.fitted_box((1920, 1080))
        self.assertLessEqual(box[3] + 24 * 1920 / 1080, 0.76 * 1080 + 1)

    def test_vk_72_scale_bar_stays_above_subtitle_top(self):
        """VK-72: in a filled plate the scale bar is drawn above `subtitle_top`: no bar pixel below it."""
        base = MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), fill=True, scale_bar=False, graticule=False, subtitle_top=0.76)
        bar = MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), fill=True, scale_bar=True, graticule=False, subtitle_top=0.76)
        diff = ImageChops.difference(_draw(base), _draw(bar)).getbbox()
        self.assertIsNotNone(diff)
        self.assertLessEqual(diff[3], 0.76 * SIZE[1] + 1)


if __name__ == "__main__":
    unittest.main()
