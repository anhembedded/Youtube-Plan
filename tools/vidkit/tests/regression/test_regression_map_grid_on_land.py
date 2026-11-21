"""Check that the FX-08 coordinate grid crosses land as well as water (VK-72)."""
import unittest
from unittest.mock import patch

from PIL import Image

from tests.fakes.doubles import FakeMapSource, make_ctx
from vidkit.core import PillowCanvas, Theme
from vidkit.fx import MapPlate
from vidkit.fx.impl.map_marks import paint_grid
from vidkit.fx.impl.map_styles import GlassMapStyle


class TestMapGridOnLand(unittest.TestCase):
    def test_regression_vk_72_grid_crosses_land_and_sea(self):
        """Tonkin long video opening, 2026-11-21: the land fill hid both coordinate axes."""
        size = (960, 540)
        ctx = make_ctx(Theme())
        style = GlassMapStyle()
        plate = MapPlate((0.0, 4.0), (102.0, 112.0, 25.0, 35.0), map_source=FakeMapSource(),
                         style=style, tilt=False, relief=False)

        def frame():
            canvas = PillowCanvas(size, ctx.theme.background)
            plate.clear_cache()
            plate.draw(canvas, 2.0, ctx)
            return canvas.image

        with patch.object(GlassMapStyle, "grid_alpha", return_value=0.0):
            without_grid = frame()
        with_grid = frame()
        for longitude, latitude in ((107.0, 30.0), (108.0, 31.5), (104.0, 30.0)):
            x, y = plate.point_xy(size, longitude, latitude)
            with self.subTest(longitude=longitude, latitude=latitude):
                pixels = [(px, py) for px in range(int(x) - 1, int(x) + 2)
                          for py in range(int(y) - 1, int(y) + 2)]
                self.assertTrue(any(with_grid.getpixel(p) != without_grid.getpixel(p) for p in pixels))

    def test_grid_preserves_map_opacity_during_fade(self):
        layer = Image.new("RGBA", (120, 80), (27, 31, 37, 128))
        alpha_before = layer.getchannel("A").tobytes()
        paint_grid(layer, (0, 0, 119, 79), (102.0, 112.0, 25.0, 35.0),
                   GlassMapStyle(), make_ctx(Theme()), 0.5)
        self.assertEqual(layer.getchannel("A").tobytes(), alpha_before)
