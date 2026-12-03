"""VK-150: normalized camera coordinates use the source picture dimensions."""
import unittest
from types import SimpleNamespace

from vidkit.core import VidkitError
from vidkit.project.impl.project_scene_builder import ProjectSceneBuilder
from vidkit.project.models.scene_model import CameraKeySpec, CameraSpec


class TestCameraUnits(unittest.TestCase):
    def test_vk150_ratio_camera_matches_pixel_camera(self):
        class Factory:
            def build(self, keys, image_size, frame_size, easing, curve=False):
                return keys
        builder = ProjectSceneBuilder.__new__(ProjectSceneBuilder)
        builder._cameras = Factory()
        scope = SimpleNamespace(pictures={"VA": SimpleNamespace(image=SimpleNamespace(size=(2000, 1000)))},
                                size=(1920, 1080), at=lambda t: t)
        pixels = CameraSpec("cam", "VA", (CameraKeySpec(0, 1000, 250, 1500),))
        ratios = CameraSpec("cam", "VA", (CameraKeySpec(0, 0.5, 0.25, 0.75),), units="ratio")
        self.assertEqual(builder._camera("cam", pixels, scope), builder._camera("cam", ratios, scope))

    def test_vk150_invalid_ratio_coordinates_are_reported(self):
        builder = ProjectSceneBuilder.__new__(ProjectSceneBuilder)
        scope = SimpleNamespace(name="SC-1", pictures={"VA": SimpleNamespace(image=SimpleNamespace(size=(2000, 1000)))},
                                size=(1920, 1080), at=lambda t: t)
        for x, w in ((0.5, 0), (0.5, -1), (1e308, 1), (0.5, 1e308), (0.5, 1200)):
            with self.assertRaises(VidkitError) as caught:
                builder._camera("cam", CameraSpec("cam", "VA", (CameraKeySpec(0, x, 0.5, w),), units="ratio"), scope)
            self.assertTrue(caught.exception.fix)

    def test_vk150_through_cannot_exceed_ratio_width_limit(self):
        builder = ProjectSceneBuilder.__new__(ProjectSceneBuilder)
        scope = SimpleNamespace(name="SC-1", pictures={"VA": SimpleNamespace(image=SimpleNamespace(size=(1920, 1080)))},
                                size=(1920, 1080), at=lambda t: t)
        camera = CameraSpec("cam", "VA", (CameraKeySpec(0, 0.5, 0.5, 1), CameraKeySpec(0.001, 0.5, 0.5, 4)), through=0.6, units="ratio")
        with self.assertRaises(VidkitError):
            builder._camera("cam", camera, scope)

    def test_vk150_curve_ratio_is_refused_until_overshoot_is_bounded(self):
        builder = ProjectSceneBuilder.__new__(ProjectSceneBuilder)
        scope = SimpleNamespace(name="SC-1", pictures={"VA": SimpleNamespace(image=SimpleNamespace(size=(1920, 1080)))},
                                size=(1920, 1080), at=lambda t: t)
        camera = CameraSpec("cam", "VA", (CameraKeySpec(0, 0.5, 0.5, 1),), ease="curve", units="ratio")
        with self.assertRaises(VidkitError):
            builder._camera("cam", camera, scope)
