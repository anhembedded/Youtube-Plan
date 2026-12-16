"""Unit tests for the strips of the safe zone scaled from the reference frame (VK-108, VK-182)."""
from __future__ import annotations

import unittest

from vidkit.qa import ReferenceSafeStrips


class TestReferenceSafeStrips(unittest.TestCase):
    def test_vk182_d234_numbers_become_288_and_499_pixels_on_a_short(self):
        """VK-182: `top` 512 and `bottom` 887 of a 1920-wide reference are 288 and 499 pixels on a 1080x1920 Short, 15% and 26% of its height (D-234)."""
        got = dict(ReferenceSafeStrips(1920).strips((1080, 1920), {"top": 512, "bottom": 887}))
        self.assertEqual((round(got["top"].height), round(got["bottom"].height)), (288, 499))
        self.assertEqual((got["top"].y0, round(got["bottom"].y1)), (0, 1920))

    def test_vk108_a_side_of_zero_or_left_out_has_no_strip_and_the_order_is_stable(self):
        """VK-108: a side with no size is left out; the sides come top, bottom, left, right."""
        got = ReferenceSafeStrips(1000).strips((500, 500), {"right": 100, "left": 40, "top": 0})
        self.assertEqual([side for side, _ in got], ["left", "right"])
        self.assertEqual([r.width for _, r in got], [20.0, 50.0])

    def test_vk108_the_scale_follows_the_width_of_the_frame(self):
        """VK-108: the same numbers are half as thick on a frame half as wide."""
        wide, narrow = (dict(ReferenceSafeStrips(1920).strips((w, 1000), {"top": 100}))["top"].height for w in (1920, 960))
        self.assertEqual((wide, narrow), (100.0, 50.0))

    def test_vk108_a_reference_width_that_cannot_scale_is_refused(self):
        """VK-108: a reference width of 0 or less raises."""
        with self.assertRaises(ValueError):
            ReferenceSafeStrips(0)


if __name__ == "__main__":
    unittest.main()
