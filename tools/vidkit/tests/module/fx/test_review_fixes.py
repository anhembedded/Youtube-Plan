import unittest

from tests.module.fx.test_effects import SIZE, drawn, make_ctx
from vidkit.core import VidkitError


class TestTimelineReview(unittest.TestCase):
    """Defects found by the independent review of tasks P, Q, R (D-070)."""

    def test_bounds_scale_with_the_frame_and_a_long_line_is_wrapped_inside_them(self):
        """Review of P, Q, R: the covered area grows with the frame (it used fixed pixel margins), and a long entry line is wrapped so no ink passes the right
        edge the bounds claim."""
        from vidkit.fx import Timeline
        layer = Timeline([("1st", "a very long line of words that cannot fit on one line of this narrow frame at all"), ("2nd", "short")], (0.0, 4.0), grow=1.0)
        ctx = make_ctx()
        small, big = layer.bounds(2.0, ctx, SIZE), layer.bounds(2.0, ctx, (SIZE[0] * 2, SIZE[1] * 2))
        self.assertAlmostEqual((big.x1 - big.x0) / (small.x1 - small.x0), 2.0, delta=0.15)
        frame = drawn(layer, 3.0)
        edge = round(SIZE[0] * Timeline.RIGHT)
        self.assertEqual(sum(1 for y in range(SIZE[1]) for x in range(edge + 2, SIZE[0]) if frame.getpixel((x, y))[0] > 200), 0)

    def test_split_compare_needs_two_values_for_real_widths_and_labels(self):
        """Review of P, Q, R: one value built fine and failed later with an IndexError while drawing; now a VidkitError at construction."""
        from vidkit.fx import SplitCompare
        for extra in ({"real_widths": (5.0,)}, {"labels": ("only one",)}):
            with self.assertRaises(VidkitError):
                SplitCompare(None, None, (0, 0, 10, 10), (0, 0, 10, 10), None, "A | B", (0.0, 2.0), **extra)
