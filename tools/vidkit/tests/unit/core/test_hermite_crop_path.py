"""Unit tests for the curved camera path (VK-77)."""
import unittest

from vidkit.core import Crop, CropKey, HermiteCropPath, VidkitError


def path(points):
    return HermiteCropPath([CropKey(t, Crop(x, y, w)) for t, x, y, w in points])


def velocity(p, t, eps=1e-3):
    a, b = p.crop_at(t - eps), p.crop_at(t + eps)
    return ((b.left - a.left) / (2 * eps), (b.top - a.top) / (2 * eps), (b.width - a.width) / (2 * eps))


class TestHermiteCropPath(unittest.TestCase):
    def test_vk_77_the_path_goes_through_every_key(self):
        """VK-77: at each key time the crop is exactly the key's crop; before the first and after the last the end crops hold."""
        p = path([(0, 100, 50, 500), (2, 300, 80, 520), (5, 380, 60, 600)])
        for t, x, y, w in [(0, 100, 50, 500), (2, 300, 80, 520), (5, 380, 60, 600)]:
            c = p.crop_at(t)
            self.assertEqual((round(c.left, 6), round(c.top, 6), round(c.width, 6)), (x, y, w))
        self.assertEqual(p.crop_at(-1.0).left, 100)
        self.assertEqual(p.crop_at(9.0).left, 380)

    def test_vk_77_keys_on_a_straight_line_at_one_speed_give_that_line(self):
        """VK-77: three keys on a line at a steady speed make a steady line (no stop, no overshoot)."""
        p = path([(0, 0, 0, 500), (2, 200, 40, 500), (4, 400, 80, 500)])
        self.assertAlmostEqual(p.crop_at(1.0).left, 100, places=6)
        self.assertAlmostEqual(p.crop_at(3.0).top, 60, places=6)

    def test_vk_77_the_speed_does_not_jump_at_a_key_where_the_direction_bends(self):
        """VK-77: keys that bend the route keep one continuous velocity through the middle key (a straight-line join would jump)."""
        p = path([(0, 0, 0, 500), (4, 400, 0, 500), (8, 600, 300, 500)])
        before, after = velocity(p, 4.0 - 1e-2), velocity(p, 4.0 + 1e-2)
        for b, a in zip(before, after):
            self.assertAlmostEqual(b, a, delta=0.02 * (abs(b) + 1))

    def test_vk_77_the_width_changes_at_a_steady_rate_on_a_log_scale(self):
        """VK-77: the zoom is interpolated on the logarithm of the width, so equal time gives an equal ratio."""
        p = path([(0, 0, 0, 400), (2, 0, 0, 800)])
        self.assertAlmostEqual(p.crop_at(1.0).width, (400 * 800) ** 0.5, places=3)

    def test_vk_77_no_keys_or_unsorted_keys_is_a_vidkit_error(self):
        """VK-77: an empty or unsorted list of keys is a VidkitError with a fix."""
        for keys in ([], [CropKey(2, Crop(0, 0, 1)), CropKey(1, Crop(0, 0, 1))]):
            with self.assertRaises(VidkitError) as cm:
                HermiteCropPath(keys)
            self.assertIn("fix:", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
