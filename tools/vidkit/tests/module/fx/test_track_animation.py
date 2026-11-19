import unittest

from PIL import Image, ImageDraw

from tests.fakes.doubles import make_ctx, make_picture
from vidkit.core import CameraBox, CameraKey, FocusCropPlanner, Picture, PillowCanvas, PlannedCameraFactory, SmoothStep, Theme, VidkitError
from vidkit.fx import RidgeSnapper, Track, TrackAnimation
from vidkit.fx.impl.polyline import cut

SIZE = (90, 160)
RED, BLUE = (200, 30, 30), (30, 30, 200)
CAMERA = PlannedCameraFactory(FocusCropPlanner(0.5, SIZE[1]), SmoothStep()).build([CameraKey(0.0, CameraBox(50, 50, 100))], (100, 100), SIZE)


def layer(*tracks, span=(0.0, 6.0)):
    return TrackAnimation(CAMERA, tracks, span)


def shot(animation, t):
    canvas = PillowCanvas(SIZE, (10, 10, 10))
    animation.draw(canvas, t, make_ctx(Theme(reference_width=SIZE[0], reference_height=SIZE[1])))
    return canvas.image.convert("RGB")


def reds(image):
    """How many pixels are clearly red."""
    raw = image.tobytes()
    return sum(1 for i in range(0, len(raw), 3) if raw[i] > 120 and raw[i + 1] < 80 and raw[i + 2] < 80)


LINE = ((20, 20), (80, 80))


class TestTrail(unittest.TestCase):
    def test_a_trail_grows_between_its_start_and_its_end_and_stays(self):
        """VK-66: before `start` nothing is drawn; the red line is longer halfway than at the first quarter, and after `until` it is whole and stays."""
        a = layer(Track(LINE, 1.0, 3.0, colour=RED, width=4, head=0))
        counts = [reds(shot(a, t)) for t in (0.5, 1.5, 2.0, 3.0, 5.0)]
        self.assertEqual(counts[0], 0)
        self.assertTrue(0 < counts[1] < counts[2] < counts[3], counts)
        self.assertGreaterEqual(counts[4], counts[3] - 2)

    def test_the_head_dot_marks_where_the_ship_is(self):
        """VK-66: with `head` above 0 a dot sits at the end of the line reached; without it the same moment shows less red."""
        with_head, without = layer(Track(LINE, 0.0, 4.0, colour=RED, head=9)), layer(Track(LINE, 0.0, 4.0, colour=RED, head=0))
        self.assertGreater(reds(shot(with_head, 2.0)), reds(shot(without, 2.0)))

    def test_the_colour_defaults_to_the_theme_accent(self):
        """VK-66: a track with no colour is drawn in the accent of the theme of the niche."""
        image = shot(layer(Track(LINE, 0.0, 1.0, width=6)), 1.0)
        raw = image.tobytes()
        self.assertIn(bytes((222, 180, 90)), {raw[i:i + 3] for i in range(0, len(raw), 3)})


class TestShot(unittest.TestCase):
    def test_a_shot_runs_as_a_short_piece_and_fades_after_it_arrives(self):
        """VK-66: a shot shows only the tail share of its line behind the head, so it is shorter than a trail at the same moment; `linger` seconds after `until` it is gone."""
        trail, torpedo = Track(LINE, 0.0, 2.0, colour=RED, head=0), Track(LINE, 0.0, 2.0, "shot", colour=RED, head=0, linger=2.0, tail=0.3)
        self.assertLess(reds(shot(layer(torpedo), 1.9)), reds(shot(layer(trail), 1.9)))
        self.assertGreater(reds(shot(layer(torpedo), 2.5)), 0)
        self.assertEqual(reds(shot(layer(torpedo), 4.2)), 0)

    def test_a_shot_with_no_linger_vanishes_when_it_arrives(self):
        """VK-66: `linger` 0 means the shot is gone the moment it reaches its end."""
        self.assertEqual(reds(shot(layer(Track(LINE, 0.0, 2.0, "shot", colour=RED, linger=0.0)), 2.1)), 0)


class TestOverlay(unittest.TestCase):
    def test_it_is_an_overlay_that_moves_and_fades_with_its_span(self):
        """VK-66, VK-15: an overlay with no source line of its own that moves; the whole drawing fades in and out at the edges of its span."""
        a = layer(Track(LINE, 0.0, 2.0), span=(1.0, 5.0))
        from vidkit.core import Span
        self.assertEqual((a.kind, a.moving, a.fx_id, a.span, a.amount(0.5), a.amount(3.0), a.amount(1.1) < 1.0), ("overlay", True, "FX-18", Span(1.0, 5.0), 0.0, 1.0, True))

    def test_the_picture_is_not_touched_outside_the_lines(self):
        """VK-66: a pixel far from every line is the canvas colour; the animation only adds lines."""
        self.assertEqual(shot(layer(Track(LINE, 0.0, 2.0, colour=RED)), 2.0).getpixel((2, 150)), (10, 10, 10))


class TestTrackErrors(unittest.TestCase):
    def test_a_wrong_track_is_an_error_with_a_fix(self):
        """VK-66, VK-42: one point, an end before the start, an unknown kind or a width of 0 each raise a VidkitError that says what to write."""
        for bad in (dict(points=((0, 0),), start=0.0, until=1.0), dict(points=LINE, start=2.0, until=1.0), dict(points=LINE, start=0.0, until=1.0, kind="wave"),
                    dict(points=LINE, start=0.0, until=1.0, width=0), dict(points=LINE, start=0.0, until=1.0, tail=0.0)):
            with self.assertRaises(VidkitError) as caught:
                Track(**bad)
            self.assertIn("FX-18", str(caught.exception))


def dashed(y, gap=True):
    """A white picture with a dashed black line across it at row `y`."""
    img = Image.new("RGBA", (400, 100), (255, 255, 255, 255))
    d = ImageDraw.Draw(img)
    for x in range(10, 390, 20 if gap else 1):
        d.line((x, y, x + (12 if gap else 1), y), fill=(0, 0, 0, 255), width=3)
    return Picture(img, (255, 255, 255))


class TestRidgeSnapper(unittest.TestCase):
    def test_a_line_read_by_eye_a_few_pixels_off_lands_on_the_dashed_line(self):
        """VK-66: points 6 pixels above a dashed line (gaps and all) are moved onto it, within 2 pixels of its row, and keep their order along the line."""
        snapped = RidgeSnapper(dashed(60)).snap([(20, 54), (200, 54), (380, 54)], 0.03)
        self.assertTrue(all(abs(y - 60) < 2.0 for _, y in snapped[5:-5]), [round(y) for _, y in snapped[::10]])
        self.assertEqual([x for x, _ in snapped], sorted(x for x, _ in snapped))

    def test_a_line_that_already_lies_on_the_line_stays_and_a_blank_picture_changes_nothing(self):
        """VK-66: points on the dashed line stay within a pixel; on a blank picture every point keeps its place."""
        on = RidgeSnapper(dashed(60)).snap([(20, 60), (380, 60)], 0.03)
        self.assertTrue(all(abs(y - 60) < 1.0 for _, y in on))
        blank = RidgeSnapper(Picture(Image.new("RGBA", (400, 100), (255, 255, 255, 255)), (255, 255, 255))).snap([(20, 50), (380, 50)], 0.03)
        self.assertTrue(all(abs(y - 50) < 0.5 for _, y in blank))

    def test_it_looks_only_as_far_as_the_reach_and_gives_the_same_answer_twice(self):
        """VK-66, VK-01: a line 40 pixels away is out of a reach of 0.03 of the width (12 pixels); two runs give the same points."""
        finder = RidgeSnapper(dashed(60))
        far = finder.snap([(20, 15), (380, 15)], 0.03)
        self.assertTrue(all(abs(y - 15) < 6 for _, y in far))
        self.assertEqual(finder.snap([(20, 54), (380, 54)], 0.03), finder.snap([(20, 54), (380, 54)], 0.03))

    def test_a_reach_outside_zero_to_a_tenth_is_an_error(self):
        """VK-66, VK-42: a reach of 0 or above 0.1 of the width, or a single point, is a VidkitError that names the effect."""
        finder = RidgeSnapper(make_picture())
        for reach, pts in ((0.0, LINE), (0.5, LINE), (0.05, LINE[:1])):
            with self.assertRaises(VidkitError) as caught:
                finder.snap(pts, reach)
            self.assertIn("FX-18", str(caught.exception))


class TestCut(unittest.TestCase):
    def test_a_piece_by_share_of_length_keeps_the_corners_inside_it(self):
        """VK-66: the piece from a quarter to three quarters of an L-shaped line starts on the first leg, keeps the corner and ends on the second; an empty or zero-length line gives none."""
        self.assertEqual(cut([(0, 0), (10, 0), (10, 10)], 0.25, 0.75), [(5.0, 0.0), (10, 0), (10.0, 5.0)])
        self.assertEqual(cut([(3, 3), (3, 3)], 0.0, 1.0), [])
