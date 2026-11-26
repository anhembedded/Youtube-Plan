"""Unit tests for FX-08 administrative regions helpers and validation (VK-89)."""
from __future__ import annotations

import unittest

from vidkit.core import VidkitError
from vidkit.fx.impl.map_regions import geojson_regions, has_timed_regions, norm_region_styles, norm_regions


class TestMapRegionsUnit(unittest.TestCase):
    """Tests for VK-89."""

    def test_vk_89_norm_regions_accepts_points_or_rings_and_defaults(self):
        """VK-89: norm_regions normalizes single `points` ring or `rings` list and applies safe defaults."""
        regs = norm_regions([
            {"name": "Long An", "points": [[106.0, 10.5], [106.5, 10.5], [106.3, 10.8]], "colour": [192, 57, 43], "label": "LONG AN"},
            {"name": "Saigon", "rings": [[[106.6, 10.7], [106.7, 10.7], [106.7, 10.8]]]},
        ])
        self.assertEqual(len(regs), 2)
        self.assertEqual(regs[0]["colour"], (192, 57, 43))
        self.assertEqual(regs[0]["label"], "LONG AN")
        self.assertEqual(len(regs[1]["rings"]), 1)

    def test_vk_89_norm_regions_rejects_bad_colour_alpha_or_ring(self):
        """VK-89: invalid ring length, bad RGB colour, alpha out of [0, 1], or inverted span raises VidkitError."""
        with self.assertRaises(VidkitError):
            norm_regions([{"points": [[1.0, 2.0], [2.0, 3.0]]}])
        with self.assertRaises(VidkitError):
            norm_regions([{"points": [[1.0, 1.0], [2.0, 1.0], [2.0, 2.0]], "colour": [300, 0, 0]}])
        with self.assertRaises(VidkitError):
            norm_regions([{"points": [[1.0, 1.0], [2.0, 1.0], [2.0, 2.0]], "fill_alpha": 1.5}])
        with self.assertRaises(VidkitError):
            norm_regions([{"points": [[1.0, 1.0], [2.0, 1.0], [2.0, 2.0]], "start": 3.0, "until": 2.0}])
        with self.assertRaises(VidkitError):
            norm_regions([{"points": [[1.0, 1.0], [2.0, 1.0], [2.0, 2.0]], "border_width": 0}])
        with self.assertRaises(VidkitError):
            norm_regions([{"points": [[1.0, 1.0], [2.0, 1.0], [2.0, 2.0]], "fill_alpha": True}])
        with self.assertRaises(VidkitError):
            norm_region_styles({"Bad": {"start": 4.0, "until": 2.0}})

    def test_vk_89_geojson_regions_extracts_polygons_and_applies_styles(self):
        """VK-89: geojson_regions extracts Polygon/MultiPolygon exterior rings + interior holes and merges styles."""
        features = [
            {
                "type": "Feature",
                "properties": {"name": "Long An"},
                "geometry": {"type": "Polygon", "coordinates": [[[106.0, 10.4], [106.6, 10.4], [106.4, 10.7], [106.0, 10.4]]]},
            },
            {
                "type": "Feature",
                "properties": {"name": "Gia Dinh"},
                "geometry": {
                    "type": "MultiPolygon",
                    "coordinates": [[
                        [[106.5, 10.6], [106.9, 10.6], [106.9, 11.0], [106.5, 11.0], [106.5, 10.6]],
                        [[106.65, 10.75], [106.75, 10.75], [106.75, 10.85], [106.65, 10.85], [106.65, 10.75]],
                    ]],
                },
            },
        ]
        styles = norm_region_styles({"*": {"fill_alpha": 0.25}, "Long An": {"colour": [192, 57, 43], "fill_alpha": 0.45, "label": "LONG AN", "start": 1.0}})
        regs = geojson_regions(features, styles=styles, name_prop="name")
        self.assertEqual([r["name"] for r in regs], ["Long An", "Gia Dinh"])
        self.assertEqual(regs[0]["colour"], (192, 57, 43))
        self.assertEqual(regs[0]["label"], "LONG AN")
        self.assertIsNone(regs[1]["colour"])
        self.assertEqual(regs[1]["fill_alpha"], 0.25)
        self.assertEqual(len(regs[1]["holes"][0]), 1)
        self.assertTrue(has_timed_regions((), styles))


if __name__ == "__main__":
    unittest.main()
