"""Unit tests for the degree labels of the map axes (VK-72, QG-7 ERR-06 of video gulf-of-tonkin-1964)."""
from __future__ import annotations

import unittest

from vidkit.fx.impl.map_marks import format_latitude, format_longitude


class TestDegreeLabels(unittest.TestCase):
    def test_vk_72_east_and_north_keep_their_suffix(self):
        """VK-72: 108 east is `108°E` and 20 north is `20°N`."""
        self.assertEqual(format_longitude(108), "108°E")
        self.assertEqual(format_latitude(20), "20°N")

    def test_vk_72_west_and_south_are_named_by_their_hemisphere(self):
        """VK-72: -77 is `77°W` and -12 is `12°S`, never a minus sign before an east or north suffix."""
        self.assertEqual(format_longitude(-77), "77°W")
        self.assertEqual(format_latitude(-12), "12°S")

    def test_vk_72_the_meridian_and_the_equator_carry_no_suffix(self):
        """VK-72: 0 is the prime meridian or the equator, so it has no hemisphere."""
        self.assertEqual(format_longitude(0), "0°")
        self.assertEqual(format_latitude(0), "0°")


if __name__ == "__main__":
    unittest.main()
