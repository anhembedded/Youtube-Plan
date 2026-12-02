"""Unit tests for the difference between two frames and the check of the older version's length (D-191 3.4, VK-109)."""
from __future__ import annotations

import unittest
from pathlib import Path
from types import SimpleNamespace as NS

from PIL import Image

from vidkit.core import VidkitError
from vidkit.project import PillowFrameDiff
from vidkit.project.impl.video_frame_cli import StandardFrameCommand


class TestPillowFrameDiff(unittest.TestCase):
    def test_two_equal_frames_give_zero_and_zero(self):
        """VK-109: the same pixels: `mean` 0 and `changed` 0."""
        a = Image.new("RGB", (8, 8), (10, 20, 30))
        self.assertEqual(PillowFrameDiff().measure(a, a.copy()), (0.0, 0.0))

    def test_one_changed_pixel_in_one_channel_is_counted_once_and_averaged_over_three_channels(self):
        """VK-109: one pixel of 4, one channel off by 30: `changed` 0.25; `mean` is 30 / 3 channels / 4 pixels."""
        a, b = Image.new("RGB", (2, 2), (10, 20, 30)), Image.new("RGB", (2, 2), (10, 20, 30))
        b.putpixel((0, 0), (10, 20, 60))
        mean, changed = PillowFrameDiff().measure(a, b)
        self.assertEqual(changed, 0.25)
        self.assertAlmostEqual(mean, 30 / 3 / 4)

    def test_the_threshold_is_zero_a_difference_of_one_counts(self):
        """VK-109: a difference of 1 level in a single channel is a changed pixel."""
        a, b = Image.new("RGB", (1, 1), (5, 5, 5)), Image.new("RGB", (1, 1), (5, 5, 6))
        self.assertEqual(PillowFrameDiff().measure(a, b)[1], 1.0)

    def test_frames_of_different_sizes_cannot_be_compared(self):
        """VK-109: a `ValueError`."""
        with self.assertRaises(ValueError):
            PillowFrameDiff().measure(Image.new("RGB", (2, 2)), Image.new("RGB", (3, 3)))


class TestOlderVersionLength(unittest.TestCase):
    def test_a_second_beyond_the_older_version_is_an_error_naming_the_file_with_a_fix(self):
        """VK-109: two versions can differ in length; a second outside the older one stops with a fix."""
        with self.assertRaises(VidkitError) as c:
            StandardFrameCommand._inside(NS(seconds=5.0), [1.0, 6.0], Path("old.json"))
        self.assertTrue(c.exception.fix)
        self.assertIn("old.json", str(c.exception))
        StandardFrameCommand._inside(NS(seconds=5.0), [1.0, 4.9], Path("old.json"))


if __name__ == "__main__":
    unittest.main()
