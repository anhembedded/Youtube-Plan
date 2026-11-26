"""Module tests for FX-08 MapPlate administrative province regions (VK-89)."""
from __future__ import annotations

import unittest

from PIL import ImageChops

from tests.fakes.doubles import FakeMapSource, make_ctx
from vidkit.core import PillowCanvas, Theme
from vidkit.fx import GlassMapStyle, MapPlate

WIN = (105.0, 108.0, 10.0, 12.0)
SIZE = (640, 360)


def _draw(plate: MapPlate, t: float = 2.0, theme: Theme | None = None):
    canvas = PillowCanvas(SIZE, (0, 0, 0))
    plate.draw(canvas, t, make_ctx(theme or Theme(map_style="dark")))
    return canvas.image.convert("RGB")


class TestMapRegionsModule(unittest.TestCase):
    """Tests for VK-89."""

    def test_vk_89_inline_regions_fill_and_border_render_without_changing_default_plate(self):
        """VK-89: a plate with regions colours pixels inside the polygon, while omitting regions preserves the exact default pixels."""
        src = FakeMapSource()
        base_a = _draw(MapPlate((0.0, 4.0), WIN, map_source=src, style=GlassMapStyle(), tilt=False))
        base_b = _draw(MapPlate((0.0, 4.0), WIN, map_source=src, style=GlassMapStyle(), tilt=False, regions=()))
        self.assertIsNone(ImageChops.difference(base_a, base_b).getbbox())

        reg = {
            "name": "Long An",
            "points": [[105.5, 10.4], [107.0, 10.4], [107.0, 11.4], [105.5, 11.4]],
            "colour": [210, 60, 50],
            "fill_alpha": 0.55,
            "label": "LONG AN",
        }
        colored = _draw(MapPlate((0.0, 4.0), WIN, map_source=src, style=GlassMapStyle(), tilt=False, regions=[reg]))
        self.assertIsNotNone(ImageChops.difference(base_a, colored).getbbox())
        self.assertIn("LONG AN", MapPlate((0.0, 4.0), WIN, regions=[reg]).text)

    def test_vk_89_region_datasets_load_geojson_features_from_map_source(self):
        """VK-89: region_datasets loads GeoJSON provinces from the injected MapSource and renders styled fills."""
        features = [
            {
                "type": "Feature",
                "properties": {"Tinh": "Saigon"},
                "geometry": {"type": "Polygon", "coordinates": [[[106.3, 10.6], [106.9, 10.6], [106.9, 11.1], [106.3, 11.1], [106.3, 10.6]]]},
            }
        ]
        src = FakeMapSource({
            "ne_50m_land.geojson": FakeMapSource().features("ne_50m_land.geojson"),
            "ne_50m_admin_0_boundary_lines_land.geojson": [],
            "provinces.geojson": features,
        })
        plain = _draw(MapPlate((0.0, 4.0), WIN, map_source=src, style=GlassMapStyle(), tilt=False))
        with_ds = _draw(MapPlate(
            (0.0, 4.0), WIN, map_source=src, style=GlassMapStyle(), tilt=False,
            region_datasets=("provinces.geojson",),
            region_styles={"Saigon": {"colour": [214, 168, 78], "fill_alpha": 0.5, "label": "SAIGON"}},
            region_name_prop="Tinh",
        ))
        self.assertIsNotNone(ImageChops.difference(plain, with_ds).getbbox())

    def test_vk_89_timed_region_respects_start_until_and_marks_moving(self):
        """VK-89: a region with start/until is visible only inside its window and sets MapPlate.moving."""
        src = FakeMapSource()
        reg = {"name": "Hau Nghia", "points": [[105.8, 10.6], [106.8, 10.6], [106.5, 11.3]], "colour": [214, 168, 78], "fill_alpha": 0.5, "start": 1.5, "until": 3.0}
        plate = MapPlate((0.0, 4.0), WIN, map_source=src, style=GlassMapStyle(), tilt=False, regions=[reg])
        self.assertTrue(plate.moving)
        self.assertEqual(plate.static_spans, ())
        before = _draw(plate, t=0.8)
        during = _draw(plate, t=2.2)
        after = _draw(plate, t=3.5)
        self.assertIsNotNone(ImageChops.difference(before, during).getbbox())
        self.assertIsNone(ImageChops.difference(before, after).getbbox())

    def test_vk_89_timed_region_styles_and_hole_cutout_and_text_rects(self):
        """VK-89: timed region_styles toggles dataset visibility, Polygon holes cut out inner enclave, and region labels expose text_rects."""
        donut = {
            "type": "Feature",
            "properties": {"name": "Gia Dinh"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [
                    [[105.5, 10.3], [107.5, 10.3], [107.5, 11.7], [105.5, 11.7], [105.5, 10.3]],
                    [[106.1, 10.6], [106.9, 10.6], [106.9, 11.4], [106.1, 11.4], [106.1, 10.6]],
                ],
            },
        }
        src = FakeMapSource({
            "ne_50m_land.geojson": FakeMapSource().features("ne_50m_land.geojson"),
            "ne_50m_admin_0_boundary_lines_land.geojson": [],
            "delta.geojson": [donut],
        })
        plain = _draw(MapPlate((0.0, 4.0), WIN, map_source=src, style=GlassMapStyle(), tilt=False))
        timed_plate = MapPlate(
            (0.0, 4.0), WIN, map_source=src, style=GlassMapStyle(), tilt=False,
            region_datasets=("delta.geojson",),
            region_styles={"Gia Dinh": {"colour": [210, 60, 50], "fill_alpha": 0.7, "label": "GIA DINH", "start": 1.2, "until": 3.0}},
        )
        self.assertTrue(timed_plate.moving)
        self.assertEqual(timed_plate.static_spans, ())
        before = _draw(timed_plate, t=0.6)
        during = _draw(timed_plate, t=2.0)
        self.assertIsNone(ImageChops.difference(plain, before).getbbox())
        self.assertIsNotNone(ImageChops.difference(plain, during).getbbox())
        cx, cy = (round(v) for v in timed_plate.point_xy(SIZE, 106.5, 11.0))
        self.assertEqual(during.getpixel((cx, cy)), plain.getpixel((cx, cy)))
        rects = timed_plate.text_rects(make_ctx(Theme(map_style="dark")), SIZE)
        self.assertTrue(any(label == "GIA DINH" for label, _ in rects))

    def test_vk_89_custom_land_and_border_datasets_are_used(self):
        """VK-89: custom land_dataset and border_dataset override default 50m Natural Earth files cleanly."""
        src = FakeMapSource({
            "ne_50m_land.geojson": FakeMapSource().features("ne_50m_land.geojson"),
            "ne_50m_admin_0_boundary_lines_land.geojson": FakeMapSource().features("ne_50m_admin_0_boundary_lines_land.geojson"),
            "hires_land.geojson": [{"type": "Feature", "properties": {}, "geometry": {"type": "Polygon", "coordinates": [[[105.2, 10.2], [107.8, 10.2], [107.8, 11.8], [105.2, 11.8], [105.2, 10.2]]]}}],
            "hires_borders.geojson": [{"type": "Feature", "properties": {}, "geometry": {"type": "LineString", "coordinates": [[105.5, 11.0], [107.5, 11.0]]}}],
        })
        default_img = _draw(MapPlate((0.0, 4.0), WIN, map_source=src, style=GlassMapStyle(), tilt=False, border_policy="dashed"))
        custom_img = _draw(MapPlate(
            (0.0, 4.0), WIN, map_source=src, style=GlassMapStyle(), tilt=False, border_policy="dashed",
            land_dataset="hires_land.geojson", border_dataset="hires_borders.geojson",
        ))
        self.assertIsNotNone(ImageChops.difference(default_img, custom_img).getbbox())


if __name__ == "__main__":
    unittest.main()
