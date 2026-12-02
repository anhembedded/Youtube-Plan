"""Unit tests for trim path and write-on (VK-131, D-199 section 3.4)."""
import unittest

from vidkit.core import VidkitError
from vidkit.fx import KeyedTrim, StaticTrim, TrimPath, TrimRange, WriteOnTrim

P = TrimPath()
LINE = [(0.0, 0.0), (100.0, 0.0)]


class TestVk131TrimPath(unittest.TestCase):
    def test_vk131_trim_keeps_the_stated_share_of_the_length(self):
        """VK-131: a trim of 0.25..0.75 of a 100 px line leaves 50 px, from x=25 to x=75."""
        piece = P.trim(LINE, TrimRange(0.25, 0.75))
        self.assertAlmostEqual(P.length(piece), 50.0)
        self.assertEqual((round(piece[0][0]), round(piece[-1][0])), (25, 75))

    def test_vk131_full_trim_returns_the_path_unchanged_and_empty_trim_nothing(self):
        """VK-131: trim 0..1 gives the same points (golden images of untrimmed lines do not move); 0..0 gives none."""
        self.assertEqual(P.trim(LINE, TrimRange(0.0, 1.0)), LINE)
        self.assertEqual(P.trim(LINE, TrimRange(0.4, 0.4)), [])

    def test_vk131_trim_outside_zero_one_is_refused_with_a_fix(self):
        """VK-131: a bad range names the fix."""
        for bad in ((-0.1, 0.5), (0.6, 0.4), (0.0, 1.2)):
            with self.assertRaises(VidkitError) as cm:
                TrimRange(*bad)
            self.assertIn("trim: [start, end]", cm.exception.fix)

    def test_vk131_shape_outlines_close_and_measure(self):
        """VK-131: a 100x50 box outline is 300 px; a circle is close to its circumference."""
        self.assertAlmostEqual(P.length(P.outline("box", (0, 0, 100, 50))), 300.0)
        self.assertAlmostEqual(P.length(P.outline("circle", (0, 0, 100, 100))), 314.16, delta=0.5)

    def test_vk131_write_on_reaches_the_end_after_the_stated_seconds(self):
        """VK-131: write_on 2 s from 1 s: nothing at 1 s, half at 2 s, all from 3 s."""
        w = WriteOnTrim(1.0, 2.0)
        self.assertEqual((w.range_at(0.5).end, w.range_at(2.0).end, w.range_at(9.0).end), (0.0, 0.5, 1.0))

    def test_vk131_keyed_trim_interpolates_and_holds_the_ends(self):
        """VK-131: keys step linearly and hold before the first and after the last."""
        k = KeyedTrim([(0.0, 0.0, 0.0), (2.0, 0.0, 1.0)])
        self.assertEqual((k.range_at(-1.0).end, k.range_at(1.0).end, k.range_at(5.0).end), (0.0, 0.5, 1.0))
        self.assertEqual(StaticTrim(TrimRange(0.2, 0.4)).range_at(9.0).start, 0.2)
        with self.assertRaises(VidkitError):
            KeyedTrim([])


if __name__ == "__main__":
    unittest.main()
