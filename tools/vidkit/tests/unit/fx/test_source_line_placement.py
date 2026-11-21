"""Unit tests: the source line placed lower in the frame and inside one column (VK-16; AMN-13 long/en shots S48 to S51, S64, S25; 2026-11-21)."""
from __future__ import annotations

import unittest

from tests.fakes.doubles import make_ctx
from vidkit.core import Theme, VidkitError
from vidkit.fx import SourceLineLayer

SIZE = (1920, 1080)
THEME = Theme(reference_width=1920, reference_height=1080, safe_left=150, safe_right=1770, source_y=56)
CTX = make_ctx(THEME)


def bounds(**kw):
    return SourceLineLayer("National Archives, Washington", (0.0, 4.0), **kw).bounds(1.0, CTX, SIZE)


class TestSourceLinePlacement(unittest.TestCase):
    def test_vk_16_y_moves_the_line_to_a_share_of_the_frame_height(self):
        """VK-16: `y` (a share of the frame height) puts the line there instead of at the theme's `source_y`."""
        top, low = bounds(), bounds(y=0.88)
        self.assertLess(top.y1, 0.1 * SIZE[1])
        self.assertAlmostEqual((low.y0 + low.y1) / 2, 0.88 * SIZE[1], delta=16)

    def test_vk_16_column_centres_the_line_in_that_half_and_keeps_it_inside(self):
        """VK-16: `column` "left" or "right" centres the line in that half and shrinks it to fit; the default line is centred on the frame."""
        left, right, whole = bounds(column="left"), bounds(column="right"), bounds()
        self.assertLessEqual(left.x1, SIZE[0] / 2)
        self.assertGreaterEqual(right.x0, SIZE[0] / 2)
        self.assertAlmostEqual((whole.x0 + whole.x1) / 2, SIZE[0] / 2, delta=3)

    def test_vk_16_bad_placement_is_a_vidkit_error_with_a_fix(self):
        """VK-16: a `y` outside 0..1 or an unknown column is a VidkitError with a fix."""
        for kw in ({"y": 1.5}, {"column": "middle"}):
            with self.subTest(kw=kw), self.assertRaises(VidkitError) as cm:
                SourceLineLayer("x", (0.0, 1.0), **kw)
            self.assertIn("fix:", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
