"""Regression: a pan froze in the half second join into the next scene, which stopped the picture and started it again (video 06 VP-006, 49 to 52 s, owner's review, 2026-11-16; VK-77, VK-48)."""
import unittest

from tests.module.project.test_camera_ease import camera


class TestJoinFreezeRegression(unittest.TestCase):
    def test_regression_a_pan_does_not_freeze_in_the_join_into_the_next_scene(self):
        """Video VP-006, 49 to 52 s (owner's review, 2026-11-16): the camera of a scene holds after its last key, and the next scene dissolves in over that held picture for 0.5 s, so the frame stopped
        and started again at every scene change of a long pan. With `"through"` the camera of the scene goes on at the same speed through the join, so the two pictures that dissolve match."""
        cam = camera({"ease": "linear", "through": 0.6})
        before = cam.crop_at(4.0).left - cam.crop_at(3.9).left
        during = cam.crop_at(4.4).left - cam.crop_at(4.3).left
        self.assertAlmostEqual(during, before, delta=0.01 * abs(before))
        self.assertNotEqual(cam.crop_at(4.5).left, cam.crop_at(4.0).left)


if __name__ == "__main__":
    unittest.main()
