"""Module test: the `FX-23` entry of a scene file builds a MiniMap through its factory, and the registry knows it (VK-75)."""
import unittest

from tests.fakes.doubles import make_picture
from vidkit.core import CameraBox, CameraKey, FocusCropPlanner, PaddedLanczosSampler, PillowFrameBlender, PlannedCameraFactory, SmoothStep, VidkitError
from vidkit.fx import MiniMap
from vidkit.project.impl.layer_factories import MiniMapFactory
from vidkit.project.models.video_build import SceneScope


class Seconds:
    def at(self, scene, moment):
        return 6.0 if isinstance(moment, str) else float(moment)


def scope() -> SceneScope:
    cameras = PlannedCameraFactory(FocusCropPlanner(0.5, 160), SmoothStep())
    camera = cameras.build([CameraKey(0.0, CameraBox(32, 32, 40))], (64, 64), (90, 160))
    return SceneScope("SC-3", "", 6.0, (90, 160), {"VA-01": make_picture(64, 64)}, {"main": camera}, PaddedLanczosSampler(), PillowFrameBlender(), cameras, Seconds())


class TestMiniMapFactory(unittest.TestCase):
    def test_vk_75_the_entry_builds_a_mini_map_with_its_span_labels_and_options(self):
        """VK-75: `camera`, `picture`, `span`, `labels`, `width` and `top` of a scene entry reach the effect; `end` closes the span."""
        layer = MiniMapFactory().make({"fx": "FX-23", "camera": "main", "picture": "VA-01", "span": [1.0, "end"], "labels": ["THÁI SƠN", "TẾ NAM"], "width": 0.7, "top": 0.08, "align": "left"}, scope())
        self.assertIsInstance(layer, MiniMap)
        self.assertEqual(layer._align, "left")
        from vidkit.core import Span
        self.assertEqual(layer.span, Span(1.0, 6.0))
        self.assertIn("TẾ NAM", layer.text)

    def test_vk_75_a_missing_camera_or_picture_names_the_scene(self):
        """VK-75: an entry with no `picture` is a VidkitError that names the scene."""
        with self.assertRaises(VidkitError) as cm:
            MiniMapFactory().make({"fx": "FX-23", "camera": "main"}, scope())
        self.assertIn("SC-3", str(cm.exception))

    def test_vk_75_the_entry_may_give_a_fixed_view_instead_of_a_camera(self):
        """VK-75: `view` in picture pixels builds a fixed window; an entry with neither `camera` nor `view` names the scene."""
        layer = MiniMapFactory().make({"fx": "FX-23", "picture": "VA-01", "view": [10, 30]}, scope())
        self.assertEqual(layer.window(0.0), (10 / 64, 30 / 64))
        with self.assertRaises(VidkitError) as cm:
            MiniMapFactory().make({"fx": "FX-23", "picture": "VA-01"}, scope())
        self.assertIn("SC-3", str(cm.exception))

    def test_vk_75_a_wrong_camera_or_picture_name_is_a_vidkit_error_naming_the_scene(self):
        """VK-75: a name that is not in the scene is a VidkitError with the scene, not a KeyError."""
        for spec in ({"fx": "FX-23", "camera": "nope", "picture": "VA-01"}, {"fx": "FX-23", "camera": "main", "picture": "VA-99"}):
            with self.assertRaises(VidkitError) as cm:
                MiniMapFactory().make(spec, scope())
            self.assertIn("SC-3", str(cm.exception))

    def test_vk_75_the_standard_registry_resolves_fx_23_to_the_mini_map_factory(self):
        """VK-75: `standard_layer_registry()` makes a MiniMap for the entry `FX-23`."""
        from vidkit.project.impl.layer_factories import standard_layer_registry
        self.assertIsInstance(standard_layer_registry().get("FX-23")(), MiniMapFactory)


if __name__ == "__main__":
    unittest.main()
