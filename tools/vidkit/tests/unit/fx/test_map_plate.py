"""Unit tests for FX-08 MapPlate (VK-72, D-022, D-108)."""
from __future__ import annotations

import unittest

from tests.fakes.doubles import FakeMapSource, make_ctx
from vidkit.core import VidkitError
from vidkit.fx import MapPlate


class TestMapPlateUnit(unittest.TestCase):
    def test_vk_72_window_validation(self):
        """VK-72: Invalid window coordinates raise VidkitError."""
        with self.assertRaises(VidkitError) as cm:
            MapPlate((0.0, 3.0), (120.0, 110.0, 20.0, 30.0))
        self.assertIn("window", str(cm.exception))
        self.assertTrue(cm.exception.fix)

    def test_vk_72_d147_window_may_reach_paracel_and_spratly(self):
        """VK-72, D-147: the tool no longer refuses a window that reaches Hoàng Sa or Trường Sa; the niche pack decides what a map may show (VK-17)."""
        MapPlate((0.0, 3.0), (110.0, 115.0, 15.0, 18.0))
        MapPlate((0.0, 3.0), (112.0, 116.0, 8.0, 11.0))

    def test_vk_72_border_policy_validation(self):
        """VK-72, D-108: Invalid border policy raises VidkitError."""
        with self.assertRaises(VidkitError) as cm:
            MapPlate((0.0, 3.0), (105.0, 125.0, 25.0, 40.0), border_policy="unknown")
        self.assertIn("border_policy", str(cm.exception))

    def test_vk_72_properties_and_bounds(self):
        """VK-72: Properties, amount and bounds behave as expected."""
        source = FakeMapSource()
        plate = MapPlate(
            (1.0, 5.0), (105.0, 125.0, 25.0, 40.0),
            map_source=source,
            places=[("Bắc Kinh", 116.4, 39.9, "r"), {"name": "Nam Kinh", "lon": 118.8, "lat": 32.0, "side": "l"}],
            route=[(116.4, 39.9), (118.8, 32.0)],
            fig="FIG. 1", title="Tuyến tuần", subtitle="1689",
            footer="OBJECTS OF ASIA", edge=0.5
        )
        from vidkit.core import Span
        self.assertEqual(plate.span, Span(1.0, 5.0))
        self.assertEqual(plate.kind, "image")
        self.assertEqual(plate.source, "Natural Earth")
        text = plate.text
        self.assertIn("FIG. 1", text)
        self.assertIn("Tuyến tuần", text)
        self.assertIn("Bắc Kinh", text)
        self.assertIn("Nam Kinh", text)

        ctx = make_ctx()
        self.assertEqual(plate.amount(0.5), 0.0)
        self.assertIsNone(plate.bounds(0.5, ctx, (1920, 1080)))
        self.assertAlmostEqual(plate.amount(3.0), 1.0)
        self.assertIsNotNone(plate.bounds(3.0, ctx, (1920, 1080)))


class TestMapPlateTiers(unittest.TestCase):
    """EPIC-018G: place tiers, the water glow and grid of a style that asks for them, the route legend (VK-72, D-147)."""

    def draw(self, **kw):
        from vidkit.core import PillowCanvas
        from vidkit.fx import DarkMapStyle
        plate = MapPlate((0.0, 4.0), (105.0, 111.5, 17.8, 22.2), map_source=FakeMapSource(), style=DarkMapStyle(), **kw)
        canvas = PillowCanvas((1080, 1920), (14, 17, 21))
        plate.draw(canvas, 2.0, make_ctx())
        return canvas.image.tobytes()

    def test_vk_72_unknown_place_tier_is_refused(self):
        """VK-72: a place tier other than major, minor or sea raises VidkitError with a fix."""
        with self.assertRaises(VidkitError) as cm:
            MapPlate((0.0, 3.0), (105.0, 111.5, 17.8, 22.2), places=[{"name": "X", "lon": 106.0, "lat": 20.0, "tier": "huge"}])
        self.assertTrue(cm.exception.fix)

    def test_vk_72_a_sea_name_is_centred_on_its_point_and_has_no_dot(self):
        """VK-72, D-147: a `sea` label is centred on its coordinates and takes part in the text of the layer."""
        plate = MapPlate((0.0, 3.0), (105.0, 111.5, 17.8, 22.2), places=[{"name": "Gulf of Tonkin", "lon": 108.0, "lat": 20.0, "tier": "sea"}],
                         map_box=(0.12, 0.28, 0.90, 0.86))
        rect = plate.label_rects((1080, 1920), make_ctx())[0]
        px, _ = plate._to_xy((1080, 1920))(108.0, 20.0)
        self.assertAlmostEqual((rect[0] + rect[2]) / 2, px, delta=1.0)
        self.assertIn("Gulf of Tonkin", plate.text)

    def test_vk_72_tiers_change_the_picture(self):
        """VK-72: the same place drawn as major, minor and sea gives three different pictures."""
        pics = {t: self.draw(places=[{"name": "Vinh", "lon": 106.0, "lat": 19.0, "tier": t}]) for t in ("major", "minor", "sea")}
        self.assertEqual(len(set(pics.values())), 3)

    def test_vk_72_route_label_is_drawn_and_listed(self):
        """VK-72: a route legend changes the picture and is part of the layer text."""
        route = [(108.0, 19.8), (111.0, 19.0)]
        plain, labelled = self.draw(route=route), self.draw(route=route, route_label="radio link")
        self.assertNotEqual(plain, labelled)
        self.assertIn("radio link", MapPlate((0.0, 3.0), (105.0, 111.5, 17.8, 22.2), route=route, route_label="radio link").text)

    def test_vk_72_zoom_from_and_route_span_animate_viewport_and_route(self):
        """VK-72: `zoom_from` and `route_span` make MapPlate moving and change frames across time."""
        from vidkit.core import PillowCanvas
        from vidkit.fx import DarkMapStyle
        plate = MapPlate(
            (0.0, 6.0),
            (104.2, 122.0, 10.2, 22.4),
            zoom_from=(105.0, 111.2, 17.4, 22.0),
            route=[(108.1, 19.4), (120.4, 17.0)],
            route_span=(1.5, 5.0),
            route_label="radio link",
            map_source=FakeMapSource(),
            style=DarkMapStyle(),
        )
        self.assertTrue(plate.moving)
        self.assertEqual(plate.static_spans, ())
        ctx = make_ctx()
        c_early, c_late = PillowCanvas((360, 640), (14, 17, 21)), PillowCanvas((360, 640), (14, 17, 21))
        plate.draw(c_early, 1.0, ctx)
        plate.draw(c_late, 5.5, ctx)
        self.assertNotEqual(c_early.image.tobytes(), c_late.image.tobytes())

    def test_vk_72_push_closes_the_window_in_on_its_centre_and_keeps_its_shape(self):
        """VK-72 (EPIC-018G): a plate with `push` moves, is not static, and its window shrinks about the centre by the factor 1 / (1 + push) at the end of the span."""
        plate = MapPlate((0.0, 4.0), (100.0, 110.0, 10.0, 20.0), push=1.0)
        self.assertTrue(plate.moving)
        self.assertEqual(plate.static_spans, ())
        self.assertEqual(plate._pushed(0.0)._window, (100.0, 110.0, 10.0, 20.0))
        self.assertEqual(plate._pushed(4.0)._window, (102.5, 107.5, 12.5, 17.5))
        self.assertFalse(MapPlate((0.0, 4.0), (100.0, 110.0, 10.0, 20.0)).moving)
        self.assertNotEqual(self.draw(push=0.5), self.draw())
