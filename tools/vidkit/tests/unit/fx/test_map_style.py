"""Tests for Theme.map_style and MapStyle strategies (EPIC-018A)."""
from __future__ import annotations

import unittest
from pathlib import Path

from tests.fakes.doubles import FakeMapSource, make_ctx
from vidkit.core import PillowCanvas, Theme, VidkitError
from vidkit.fx import DarkMapStyle, MapPlate, PaperMapStyle, VellumMapStyle
from vidkit.project import JsonNichePackLoader
from vidkit.project.impl.layer_factories import standard_layer_registry
from vidkit.project.impl.plate_options import map_style_named
from vidkit.project.models.video_build import SceneScope


class TestMapStyle(unittest.TestCase):
    def test_theme_map_style_validation(self):
        self.assertEqual(Theme().map_style, "paper")
        self.assertEqual(Theme(map_style="dark").map_style, "dark")
        with self.assertRaises(VidkitError) as caught:
            Theme(map_style="neon")
        self.assertIn("fix:", str(caught.exception))

    def test_paper_map_style_matches_default_byte_for_byte(self):
        ctx = make_ctx()
        default_plate = MapPlate((0.0, 4.0), (103.0, 128.0, 27.0, 42.0), map_source=FakeMapSource(), title="Test")
        paper_plate = MapPlate((0.0, 4.0), (103.0, 128.0, 27.0, 42.0), map_source=FakeMapSource(), title="Test", style=PaperMapStyle())
        c1, c2 = PillowCanvas((360, 240), (10, 20, 30)), PillowCanvas((360, 240), (10, 20, 30))
        default_plate.draw(c1, 2.0, ctx)
        paper_plate.draw(c2, 2.0, ctx)
        self.assertEqual(c1.image.tobytes(), c2.image.tobytes())

    def test_dark_map_style_renders_dark_sea_and_light_text(self):
        ctx = make_ctx(Theme(map_style="dark"))
        plate = MapPlate((0.0, 4.0), (103.0, 128.0, 27.0, 42.0), map_source=FakeMapSource(), title="Tonkin", style=DarkMapStyle())
        canvas = PillowCanvas((360, 240), (0, 0, 0))
        plate.draw(canvas, 2.0, ctx)
        box = plate.fitted_box((360, 240))
        cx, cy = round((box[0] + box[2]) / 2), round((box[1] + box[3]) / 2)
        pixel = canvas.image.getpixel((cx, cy))
        self.assertLess(pixel[0], 60)
        self.assertLess(pixel[1], 60)
        self.assertLess(pixel[2], 60)

    def test_standard_layer_registry_selects_map_style_from_theme(self):
        class _M:
            def at(self, s, x): return float(x)
        reg = standard_layer_registry(Theme(map_style="dark"), map_source=FakeMapSource())
        scope = SceneScope(name="SC-1", source="Natural Earth", seconds=4.0, size=(1920, 1080), pictures={}, cameras={},
                           sampler=None, blender=None, camera_factory=None, moment=_M())
        layer = reg.get("FX-08")().make({"fx": "FX-08", "window": [103.0, 128.0, 27.0, 42.0], "span": [0.0, 4.0]}, scope)
        self.assertIsInstance(layer, MapPlate)
        self.assertIsInstance(layer._style, DarkMapStyle)

    def test_amn13_pack_loads_with_dark_map_style(self):
        repo = Path(__file__).resolve().parents[5]
        pack = JsonNichePackLoader(repo).load("AMN-13")
        self.assertEqual(pack.theme.map_style, "dark")


    def test_dark_style_opts_in_to_depth_and_tidy_ticks_paper_does_not(self):
        """VK-72 (EPIC-018G): the dark style gives the water a glow and a faint grid and tidy latitude numbers; the paper style keeps all three off."""
        theme = Theme()
        self.assertIsNotNone(DarkMapStyle().sea_glow(theme))
        self.assertGreater(DarkMapStyle().grid_alpha(), 0.0)
        self.assertTrue(DarkMapStyle().tidy_ticks())
        self.assertIsNone(PaperMapStyle().sea_glow(theme))
        self.assertEqual(PaperMapStyle().grid_alpha(), 0.0)
        self.assertFalse(PaperMapStyle().tidy_ticks())

    def test_vk_90_vellum_map_style_contract_and_registry(self):
        """VK-90: Theme(map_style='vellum'), map_style_named('vellum'), and standard_layer_registry select VellumMapStyle."""
        theme = Theme(map_style="vellum")
        self.assertEqual(theme.map_style, "vellum")
        style = map_style_named("vellum")
        self.assertIsInstance(style, VellumMapStyle)
        self.assertEqual(style.sea_fill(theme), (168, 163, 150))
        self.assertEqual(style.land_fill(theme), (243, 226, 196))
        self.assertTrue(style.textured_relief())
        self.assertAlmostEqual(style.zone_fill_alpha(), 0.22)
        self.assertEqual(style.zone_colour(theme), (226, 166, 78))
        self.assertFalse(PaperMapStyle().textured_relief())
        self.assertIsNone(PaperMapStyle().zone_fill_alpha())
        self.assertIsNone(PaperMapStyle().zone_colour(theme))
        reg = standard_layer_registry(theme, map_source=FakeMapSource())
        self.assertIsInstance(reg.get("FX-08")()._style, VellumMapStyle)
