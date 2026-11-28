"""Module tests for VellumMapStyle (VK-90): antique parchment land, cool stone-olive ocean drop shadow, ridged terrain and Contact Sphere zones."""
from __future__ import annotations

import unittest
from unittest.mock import patch

from PIL import ImageChops

from tests.fakes.doubles import FakeMapSource, make_ctx
from vidkit.core import PillowCanvas, Theme
from vidkit.fx import MapPlate, VellumMapStyle

WIN = (103.0, 128.0, 27.0, 42.0)
SIZE = (640, 360)


def _draw(plate: MapPlate, t: float = 2.0):
    canvas = PillowCanvas(SIZE, (243, 226, 196))
    plate.draw(canvas, t, make_ctx(Theme(map_style="vellum")))
    return canvas.image.convert("RGB")


class TestVellumMapStyle(unittest.TestCase):
    def test_vk_90_vellum_renders_parchment_land_and_stone_olive_sea(self):
        """VK-90: VellumMapStyle renders antique parchment land and cool stone-olive ocean distinct from PaperMapStyle."""
        plate = MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), style=VellumMapStyle())
        vellum = _draw(plate)
        paper_c = PillowCanvas(SIZE, (243, 240, 233))
        MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource()).draw(paper_c, 2.0, make_ctx(Theme()))
        self.assertIsNotNone(ImageChops.difference(vellum, paper_c.image.convert("RGB")).getbbox())
        sx, sy = (round(v) for v in plate.point_xy(SIZE, 127.0, 34.0))
        lx, ly = (round(v) for v in plate.point_xy(SIZE, 115.0, 34.0))
        sea_px, land_px = vellum.getpixel((sx, sy)), vellum.getpixel((lx, ly))
        self.assertLess(abs(sea_px[0] - sea_px[2]), 35)
        self.assertLess(sea_px[0], 200)
        self.assertGreater(land_px[0] - land_px[2], 25)
        self.assertGreater(land_px[0], 180)

    def test_vk_90_vellum_pillow_fallback_without_opencv(self):
        """VK-90: when OpenCV/NumPy are absent, VellumMapStyle falls back cleanly to Pillow and preserves land/sea fills."""
        plate = MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), style=VellumMapStyle())
        with patch("vidkit.fx.impl.map_vellum.cv2", None), patch("vidkit.fx.impl.map_vellum.np", None):
            img = _draw(plate)
        sx, sy = (round(v) for v in plate.point_xy(SIZE, 127.0, 34.0))
        lx, ly = (round(v) for v in plate.point_xy(SIZE, 115.0, 34.0))
        self.assertEqual(img.getpixel((sx, sy)), (168, 163, 150))
        self.assertEqual(img.getpixel((lx, ly)), (243, 226, 196))

    def test_vk_90_vellum_contact_sphere_zones_render_cleanly(self):
        """VK-90: translucent golden-amber Contact Sphere zones appear inside VellumMapStyle plate."""
        off = _draw(MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), style=VellumMapStyle()))
        zone = {"lon": 122.0, "lat": 32.0, "radius_km": 350, "label": "Relay Hub"}
        on = _draw(MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), style=VellumMapStyle(), zones=[zone]))
        self.assertIsNotNone(ImageChops.difference(off, on).getbbox())
        self.assertIn("Relay Hub", MapPlate((0.0, 4.0), WIN, zones=[zone]).text)

    def test_vk_90_curve_tracks_notes_dashed_borders_and_legend(self):
        """VK-90: VellumMapStyle renders Catmull-Rom curve tracks ('gold'/'dark'/'dashed'), place notes, fine dashed borders, and bottom-right legend card."""
        base = _draw(MapPlate((0.0, 4.0), WIN, map_source=FakeMapSource(), style=VellumMapStyle(), fill=True, graticule=False))
        rich = _draw(MapPlate(
            (0.0, 4.0), WIN, map_source=FakeMapSource(), style=VellumMapStyle(), fill=True, graticule=False, border_policy="dashed",
            places=[{"name": "Hub A", "note": "Silk road hub", "lon": 112.0, "lat": 34.0, "side": "above", "tier": "major"}],
            tracks=[
                {"points": [[106.0, 30.0], [112.0, 34.0], [120.0, 33.0]], "kind": "curve", "style": "gold"},
                {"points": [[106.0, 30.0], [114.0, 36.0], [120.0, 33.0]], "kind": "curve", "style": "dark"},
                {"points": [[106.0, 30.0], [113.0, 31.0], [120.0, 33.0]], "kind": "curve", "style": "dashed"},
            ],
            legend=[{"style": "gold", "label": "Main relay"}, {"style": "sphere", "label": "Contact sphere"}],
        ))
        self.assertIsNotNone(ImageChops.difference(base, rich).getbbox())
        leg_px = rich.getpixel((round(SIZE[0] * 0.85), round(SIZE[1] * 0.85)))
        self.assertGreater(leg_px[0], 210)


if __name__ == "__main__":
    unittest.main()
