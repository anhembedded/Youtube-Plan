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

    def test_vk_72_d022_no_go_rejection(self):
        """VK-72, D-022: Map window reaching Paracel (Hoàng Sa) or Spratly (Trường Sa) raises VidkitError."""
        # Hoàng Sa: (110.9, 113.0, 15.6, 17.2)
        with self.assertRaises(VidkitError) as cm_hs:
            MapPlate((0.0, 3.0), (110.0, 115.0, 15.0, 18.0))
        self.assertIn("Hoàng Sa", str(cm_hs.exception))
        self.assertIn("D-022", str(cm_hs.exception))

        # Trường Sa: (111.0, 118.0, 6.0, 12.2)
        with self.assertRaises(VidkitError) as cm_ts:
            MapPlate((0.0, 3.0), (112.0, 116.0, 8.0, 11.0))
        self.assertIn("Trường Sa", str(cm_ts.exception))
        self.assertIn("D-022", str(cm_ts.exception))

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
