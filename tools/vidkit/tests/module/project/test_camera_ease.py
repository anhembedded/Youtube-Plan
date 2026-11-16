"""Module tests: the `ease` of a camera in the scene file (VK-76)."""
import unittest

from tests.fakes.doubles import make_picture
from tests.module.project.test_video_builder import builder
from vidkit.core import FocusCropPlanner, PaddedLanczosSampler, PillowFrameBlender, PlannedCameraFactory, SmoothStep, VidkitError
from vidkit.project.models.video_build import SceneScope


class Seconds:
    def at(self, scene, moment):
        return 4.0 if isinstance(moment, str) else float(moment)


def camera(extra):
    cameras = PlannedCameraFactory(FocusCropPlanner(0.5, 160), SmoothStep())
    scope = SceneScope("SC-3", "", 4.0, (90, 160), {"VA-01": make_picture(2800, 140)}, {}, PaddedLanczosSampler(), PillowFrameBlender(), cameras, Seconds())
    spec = {"picture": "VA-01", "keys": [{"t": 0, "x": 500, "y": 70, "w": 200}, {"t": 2, "x": 1400, "y": 70, "w": 200}, {"t": "end", "x": 2300, "y": 70, "w": 200}], **extra}
    return builder()._camera("main", spec, scope)


class TestCameraEaseInTheSceneFile(unittest.TestCase):
    def steps(self, cam):
        xs = [cam.crop_at(i * 0.1).left for i in range(41)]
        return [b - a for a, b in zip(xs, xs[1:])]

    def test_vk_76_linear_ease_keeps_one_speed_through_the_keys(self):
        """VK-76: `"ease": "linear"` makes the pan of three keys even; without it (or with `"smooth"`) it slows at the middle key."""
        even = self.steps(camera({"ease": "linear"}))
        self.assertAlmostEqual(min(even), max(even), delta=0.01 * max(even))
        for extra in ({}, {"ease": "smooth"}):
            smooth = self.steps(camera(extra))
            self.assertLess(min(smooth), 0.2 * max(smooth))

    def test_vk_77_curve_ease_builds_a_smooth_curve_camera(self):
        """VK-77: `"ease": "curve"` builds a camera whose speed does not stop at the middle key."""
        cam = camera({"ease": "curve"})
        steps = self.steps(cam)
        self.assertGreater(min(steps), 0.9 * max(steps))

    def test_vk_77_through_keeps_the_camera_moving_past_its_last_key(self):
        """VK-77: `"through": 0.6` carries the move of the last segment on for 0.6 s past the last key; without it the camera holds (the join into the next scene then shows a frozen picture)."""
        moving, holding = camera({"ease": "linear", "through": 0.6}), camera({"ease": "linear"})
        end = 4.0
        self.assertEqual(holding.crop_at(end + 0.3).left, holding.crop_at(end).left)
        speed = (moving.crop_at(end).left - moving.crop_at(end - 1.0).left) / 1.0
        self.assertAlmostEqual(moving.crop_at(end + 0.3).left - moving.crop_at(end).left, speed * 0.3, delta=0.01 * abs(speed))

    def test_vk_76_an_unknown_ease_is_a_vidkit_error_that_names_the_scene(self):
        """VK-76: a word other than `linear` or `smooth` is a VidkitError with a fix."""
        with self.assertRaises(VidkitError) as cm:
            camera({"ease": "bouncy"})
        self.assertIn("SC-3", str(cm.exception))
        self.assertIn("fix:", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
