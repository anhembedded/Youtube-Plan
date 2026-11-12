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


class TestWordHighlight(unittest.TestCase):
    CUE = [(0.0, 4.0, "alpha beta gamma delta")]

    def accent_pixels(self, layer, t):
        accent = make_ctx().theme.accent
        frame = drawn(layer, t)
        hits = [x for x in range(SIZE[0]) for y in range(SIZE[1]) if all(abs(a - b) < 30 for a, b in zip(frame.getpixel((x, y)), accent))]
        return hits

    def test_the_word_being_said_is_found_by_the_share_of_characters(self):
        """VK-24 (D-082): in a cue of 4 s with words of 5, 4, 5 and 5 characters (each with its space) the words are said from 0 s, 1.2 s, 2.1 s and 3.3 s: at the
        middle of each the spoken word is that one, and between cues there is none."""
        from vidkit.fx import SubtitleLayer
        layer = SubtitleLayer(self.CUE, (0.0, 5.0))
        self.assertEqual([layer.spoken_word(t) for t in (0.3, 1.5, 2.5, 3.8)], [0, 1, 2, 3])
        self.assertEqual((layer.spoken_word(4.5), layer.spoken_word(0.0)), (None, 0))

    def test_the_spoken_word_is_drawn_in_the_accent_colour_and_moves_along_the_line(self):
        """VK-24 (D-082): with `highlight` there are accent-coloured pixels while the cue shows, they sit further right when a later word is said, and without
        `highlight` there are none."""
        from vidkit.fx import SubtitleLayer
        on, off = SubtitleLayer(self.CUE, (0.0, 5.0), highlight=True), SubtitleLayer(self.CUE, (0.0, 5.0))
        early, late = self.accent_pixels(on, 0.5), self.accent_pixels(on, 3.7)
        self.assertGreater(len(early), 20)
        self.assertGreater(len(late), 20)
        self.assertGreater(sum(late) / len(late), sum(early) / len(early) + 20)
        self.assertEqual(self.accent_pixels(off, 0.5), [])
