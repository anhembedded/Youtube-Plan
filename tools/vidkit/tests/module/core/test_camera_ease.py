"""Module tests: a camera built with its own easing (VK-76)."""
import unittest

from vidkit.core import CameraBox, CameraKey, FocusCropPlanner, LinearEasing, PlannedCameraFactory, SmoothStep

KEYS = [CameraKey(0.0, CameraBox(1000, 700, 600)), CameraKey(2.0, CameraBox(2000, 700, 600)), CameraKey(4.0, CameraBox(3000, 700, 600))]


def lefts(camera, step=0.1):
    return [camera.crop_at(i * step).left for i in range(round(4 / step) + 1)]


class TestCameraEase(unittest.TestCase):
    def factory(self):
        return PlannedCameraFactory(FocusCropPlanner(0.5, 1920), SmoothStep())

    def test_vk_76_the_factory_easing_stays_the_default(self):
        """VK-76: with no easing given the keys are joined with the factory's smooth step, so the pan slows to a stop at the middle key."""
        xs = lefts(self.factory().build(KEYS, (28000, 1400), (1080, 1920)))
        steps = [b - a for a, b in zip(xs, xs[1:])]
        self.assertLess(min(steps), 0.2 * max(steps))

    def test_vk_76_a_given_easing_replaces_it_and_the_pan_goes_on_at_one_speed_through_every_key(self):
        """VK-76: with `LinearEasing()` the pan covers the same distance in every equal time step across the middle key."""
        xs = lefts(self.factory().build(KEYS, (28000, 1400), (1080, 1920), LinearEasing()))
        steps = [b - a for a, b in zip(xs, xs[1:])]
        self.assertAlmostEqual(min(steps), max(steps), delta=0.01 * max(steps))

    def test_vk_77_a_curve_goes_through_the_keys_with_one_velocity_through_a_bend(self):
        """VK-77: `curve=True` joins keys that bend along one smooth curve: the speed just before and just after the bend key is the same (straight joins would jump)."""
        keys = [CameraKey(0.0, CameraBox(1000, 700, 600)), CameraKey(4.0, CameraBox(2000, 700, 600)), CameraKey(8.0, CameraBox(2500, 1100, 600))]
        cam = self.factory().build(keys, (28000, 1400), (1080, 1920), curve=True)
        before = (cam.crop_at(3.99).left - cam.crop_at(3.97).left) / 0.02
        after = (cam.crop_at(4.03).left - cam.crop_at(4.01).left) / 0.02
        self.assertAlmostEqual(before, after, delta=0.03 * abs(before))


if __name__ == "__main__":
    unittest.main()
