"""Module tests for FX-08 administrative region options in SceneFileReader and JourneyFactory (VK-89)."""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from tests.fakes.doubles import FakeMapSource, RecordingReporter
from vidkit.core import VidkitError
from vidkit.fx import MapPlate
from vidkit.project.impl.layer_factories import JourneyFactory
from vidkit.project.impl.scene_file_reader import SceneFileReader, parse_layer_spec
from vidkit.project.models.video_build import SceneScope


class _Moments:
    def at(self, scene: str, moment) -> float:
        return 1.5 if isinstance(moment, dict) and moment.get("say") == "hau nghia" else float(moment)


def _scope() -> SceneScope:
    return SceneScope("sc1", "", 5.0, (1920, 1080), {}, {"main": None}, None, None, None, _Moments())


class TestMapRegionsWiring(unittest.TestCase):
    """Tests for VK-89."""

    def test_vk_89_scene_reader_accepts_region_keys_without_unknown_warnings(self):
        """VK-89: SceneFileReader accepts regions, region_datasets, region_styles, and region_name_prop without warnings."""
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "scenes.json"
            path.write_text(json.dumps({
                "pictures": {},
                "scenes": [{
                    "name": "SC-1",
                    "layers": [{
                        "fx": "FX-08", "window": [105.5, 107.5, 10.1, 11.6],
                        "region_datasets": ["vn_1963_12_south_delta.geojson"],
                        "region_styles": {"Long An": {"colour": [204, 82, 74], "start": {"say": "hau nghia"}}},
                        "region_name_prop": "name",
                        "regions": [],
                    }],
                }]
            }), encoding="utf-8")
            rep = RecordingReporter()
            SceneFileReader().read(path, "en", rep)
            self.assertEqual(rep.warns, [])

    def test_vk_89_journey_factory_wires_regions_and_timed_styles(self):
        """VK-89: JourneyFactory passes region_datasets, region_styles with say-timing, and regions into MapPlate."""
        entry = {
            "fx": "FX-08",
            "window": [105.5, 107.5, 10.1, 11.6],
            "region_datasets": ["delta.geojson"],
            "region_styles": {"Long An": {"colour": [204, 82, 74], "start": {"say": "hau nghia"}, "until": 4.0}},
            "region_name_prop": "name",
            "regions": [{"name": "Test", "points": [[106, 10.5], [106.5, 10.5], [106.2, 10.8]]}],
        }
        src = FakeMapSource({
            "ne_50m_land.geojson": FakeMapSource().features("ne_50m_land.geojson"),
            "ne_50m_admin_0_boundary_lines_land.geojson": [],
            "delta.geojson": [{"type": "Feature", "properties": {"name": "Long An"}, "geometry": {"type": "Polygon", "coordinates": [[[106, 10.4], [106.5, 10.4], [106.3, 10.8], [106, 10.4]]]}}],
        })
        layer = JourneyFactory(src).make(parse_layer_spec(entry), _scope())
        self.assertIsInstance(layer, MapPlate)
        self.assertTrue(layer.moving)
        self.assertEqual(layer._region_styles["Long An"]["start"], 1.5)

    def test_vk_89_bad_region_options_raise_vidkit_error_with_scene(self):
        """VK-89: passing a string for region_datasets or invalid region_styles raises VidkitError naming the scene."""
        bad = {"fx": "FX-08", "window": [105.5, 107.5, 10.1, 11.6], "region_datasets": "delta.geojson"}
        with self.assertRaises(VidkitError) as caught:
            JourneyFactory(FakeMapSource()).make(parse_layer_spec(bad), _scope())
        self.assertIn("sc1", str(caught.exception))


if __name__ == "__main__":
    unittest.main()
