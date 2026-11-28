"""Module tests for the scene-file keys of the FX-08 map gaps and `picture_tones` (VK-72, EPIC-018H)."""
from __future__ import annotations

import unittest

from PIL import Image

from tests.fakes.doubles import FakeMapSource
from vidkit.core import Picture, Theme, VidkitError
from vidkit.fx import GlassMapStyle, MapPlate, VellumMapStyle
from vidkit.project.impl.layer_factories import JourneyFactory, standard_layer_registry
from vidkit.project.impl.project_scene_builder import ProjectSceneBuilder
from vidkit.project.impl.scene_file_reader import parse_layer_spec
from vidkit.project.models.video_build import SceneScope


class _Moments:
    def at(self, scene: str, moment: float) -> float:
        return float(moment)


def _scope() -> SceneScope:
    return SceneScope("sc1", "", 5.0, (1920, 1080), {}, {"main": None}, None, None, None, _Moments())


class TestMapKeys(unittest.TestCase):
    def test_vk_72_new_keys_reach_the_plate(self):
        """VK-72: tracks, zones, fill, descend_from, label_scale, subtitle_top and look in a scene entry arrive in the MapPlate."""
        entry = {"fx": "FX-08", "window": [105.0, 110.0, 17.0, 21.0], "fill": True, "descend_from": [80.0, 130.0, -10.0, 35.0], "look": "glass",
                 "tracks": [{"points": [[107, 18], [108, 19]], "label": "ARC"}], "zones": [{"lon": 107.5, "lat": 18.5, "radius_km": 50, "label": "Z"}],
                 "label_scale": 1.5, "subtitle_top": 0.76, "tilt": False}
        layer = JourneyFactory(FakeMapSource()).make(parse_layer_spec(entry), _scope())
        self.assertIsInstance(layer, MapPlate)
        self.assertTrue(layer.moving)
        self.assertIn("ARC", layer.text)
        self.assertEqual(layer.window_at(0.0), (80.0, 130.0, -10.0, 35.0))

    def test_vk_72_unknown_look_is_refused(self):
        """VK-72: an unknown `look` is an error that names the scene and says how to fix it."""
        with self.assertRaises(VidkitError) as caught:
            JourneyFactory().make(parse_layer_spec({"fx": "FX-08", "window": [105.0, 110.0, 17.0, 21.0], "look": "neon"}), _scope())
        self.assertIn("fix:", str(caught.exception))

    def test_vk_72_theme_glass_selects_glass_style(self):
        """VK-72: a theme with `map_style: glass` makes the plates of its niche glass."""
        registry = standard_layer_registry(Theme(map_style="glass"), FakeMapSource())
        self.assertIsInstance(registry.get("FX-08")()._style, GlassMapStyle)

    def test_vk_90_scene_look_vellum_wires_through_journey_factory(self):
        """VK-90: scenes.json entry with `look: vellum` and `legend` builds a MapPlate using VellumMapStyle."""
        entry = {
            "fx": "FX-08", "window": [103.0, 128.0, 27.0, 42.0], "look": "vellum", "fill": True, "border_policy": "dashed",
            "tracks": [{"points": [[106, 30], [112, 34], [120, 33]], "kind": "curve", "style": "gold"}],
            "legend": [{"style": "gold", "label": "Main relay"}],
        }
        layer = JourneyFactory(FakeMapSource()).make(parse_layer_spec(entry), _scope())
        self.assertIsInstance(layer, MapPlate)
        self.assertIsInstance(layer._style, VellumMapStyle)
        self.assertEqual(len(layer._legend), 1)


class TestPictureTones(unittest.TestCase):
    def _picture(self) -> Picture:
        return Picture(Image.new("RGBA", (40, 20), (250, 250, 250, 255)), (250, 250, 250))

    def test_vk_72_picture_without_a_tone_is_untouched(self):
        """VK-72: only the pictures named in `picture_tones` change."""
        pic = self._picture()
        self.assertIs(ProjectSceneBuilder._toned("VA-1", pic, {"VA-2": {"mode": "night"}}, "scenes.json"), pic)

    def test_vk_72_named_picture_is_toned_and_covered(self):
        """VK-72: a picture in `picture_tones` is dimmed or toned, and its covered rectangles are painted."""
        out = ProjectSceneBuilder._toned("VA-1", self._picture(), {"VA-1": {"mode": "night", "cover": [[0, 0, 0.5, 0.5]]}}, "scenes.json")
        self.assertEqual(out.image.getpixel((2, 2))[:3], (15, 18, 22))
        self.assertLess(sum(out.image.getpixel((35, 15))[:3]), 150)

    def test_vk_72_bad_tone_names_the_file(self):
        """VK-72: a bad tone entry is refused with the file and a fix."""
        with self.assertRaises(VidkitError) as caught:
            ProjectSceneBuilder._toned("VA-1", self._picture(), {"VA-1": {"mode": "sepia"}}, "scenes.json")
        self.assertIn("scenes.json", str(caught.exception))


if __name__ == "__main__":
    unittest.main()
