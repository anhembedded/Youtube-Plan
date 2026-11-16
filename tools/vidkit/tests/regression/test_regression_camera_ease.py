"""Regression: a camera with several keys stopped at every key and set off again, so a long pan looked like it stuttered (video 06 VP-006, owner's review, 2026-11-16; VK-76, VK-48)."""
import unittest

from tests.module.project.test_camera_ease import camera


class TestCameraStutterRegression(unittest.TestCase):
    def test_regression_a_long_pan_through_several_keys_does_not_stop_at_each_key(self):
        """Video VP-006 SC-3 to SC-6 (owner's review, 2026-11-16): a pan written as several keys slowed to a stop at each one (smooth step between every pair), which is the stutter the owner saw.
        With `"ease": "linear"` the speed in the second before and after the middle key is the same."""
        cam = camera({"ease": "linear"})
        mean = (cam.crop_at(4.0).left - cam.crop_at(0.0).left) / 4.0
        at_key = (cam.crop_at(2.05).left - cam.crop_at(1.95).left) / 0.1
        self.assertGreater(at_key, 0.9 * mean, "the camera slows to a stop at the middle key")

if __name__ == "__main__":
    unittest.main()
