"""Unit tests for the ratio frame (VK-164, CR-3, EPIC-041B)."""
import unittest

from vidkit.timeline import EditFrame, RatioFrameFitter, TimelineError

FITTER = RatioFrameFitter()
WIDE, SQUARE, TALL = (2000, 1000), (1000, 1000), (1080, 1920)


def fit(frame, picture=WIDE, out=(1920, 1080), subjects=None):
    return tuple(round(v, 6) for v in FITTER.fit(frame, picture, out, subjects or {}))


class TestVk164Fit(unittest.TestCase):
    def test_vk164_box_is_grown_to_the_frame_ratio_inside_the_picture(self):
        """VK-164: a box of another shape is grown around its centre to the shape of the video, then moved inside the picture."""
        self.assertEqual(fit(EditFrame(box=(0.0, 0.0, 0.5, 0.5)), out=(1000, 500)), (0.25, 0.25, 0.5))
        x, y, w = fit(EditFrame(box=(0.0, 0.0, 0.2, 1.0)), picture=(2000, 1000), out=(1000, 1000))
        self.assertEqual((x, y, w), (0.25, 0.5, 0.5))                           # grown to 1000 x 1000 and pushed in from the left edge
        self.assertGreaterEqual(x - w / 2, -1e-9)

    def test_vk164_without_box_the_largest_frame_is_placed_by_anchor(self):
        """VK-164: the biggest crop of the video's shape; `anchor` chooses the side that has room."""
        self.assertEqual(fit(EditFrame(), out=(1000, 1000)), (0.5, 0.5, 0.5))
        self.assertEqual(fit(EditFrame(anchor="left"), out=(1000, 1000)), (0.25, 0.5, 0.5))
        self.assertEqual(fit(EditFrame(anchor="right"), out=(1000, 1000)), (0.75, 0.5, 0.5))
        self.assertEqual(fit(EditFrame(anchor="top"), picture=TALL, out=(1080, 1080)), (0.5, 0.28125, 1.0))
        self.assertEqual(fit(EditFrame(anchor="bottom"), picture=TALL, out=(1080, 1080)), (0.5, 0.71875, 1.0))

    def test_vk164_zoom_divides_the_crop_and_keeps_the_anchor(self):
        """VK-164: zoom 2 halves the width of the crop; the crop stays on its side."""
        self.assertEqual(fit(EditFrame(zoom=2.0), out=(1000, 1000)), (0.5, 0.5, 0.25))
        self.assertEqual(fit(EditFrame(zoom=2.0, anchor="left"), out=(1000, 1000)), (0.125, 0.5, 0.25))

    def test_vk164_focus_centres_on_the_subject_and_stays_inside(self):
        """VK-164: `focus` is the centre of the subject box, pushed inside the picture when it is near an edge."""
        subjects = {"a": (0.4, 0.3, 0.6, 0.7), "edge": (0.0, 0.0, 0.1, 0.2)}
        self.assertEqual(fit(EditFrame(focus="a", zoom=2.0), subjects=subjects, out=(1000, 1000)), (0.5, 0.5, 0.25))
        x, y, w = fit(EditFrame(focus="edge", zoom=2.0), subjects=subjects, out=(1000, 1000))
        self.assertEqual((x, y, w), (0.125, 0.25, 0.25))

    def test_vk164_a_frame_larger_than_the_picture_is_tl07(self):
        """VK-164, TL-07: a picture too narrow for the video's shape, or an unknown focus."""
        with self.assertRaises(TimelineError) as ctx:
            FITTER.fit(EditFrame(box=(0.0, 0.0, 1.0, 1.0)), (1000, 1000), (2000, 1000), {})
        self.assertEqual(ctx.exception.code, "TL-07")
        with self.assertRaises(TimelineError) as ctx:
            FITTER.fit(EditFrame(focus="nobody"), WIDE, (1000, 1000), {"a": (0, 0, 1, 1)})
        self.assertEqual(ctx.exception.code, "TL-07")
        self.assertIn("nobody", str(ctx.exception))

    def test_vk164_move_is_the_end_frame_and_inherits_what_it_does_not_write(self):
        """VK-164: the end of a push-in writes only `zoom`; the box comes from `frame`."""
        frame = EditFrame(box=(0.25, 0.25, 0.75, 0.75))
        end = EditFrame(zoom=1.5).inherit(frame)
        start_x, start_y, start_w = fit(frame, out=(1000, 1000))
        end_x, end_y, end_w = fit(end, out=(1000, 1000))
        self.assertEqual((start_x, start_y, end_x, end_y), (0.5, 0.5, 0.5, 0.5))
        self.assertAlmostEqual(end_w, start_w / 1.5, places=5)

    def test_vk164_output_is_ratios_never_pixels(self):
        """VK-164: the result is the centre and width as ratios of the picture (units ratio)."""
        for frame in (EditFrame(), EditFrame(zoom=1.7, anchor="right"), EditFrame(box=(0.1, 0.1, 0.4, 0.5))):
            for value in fit(frame):
                self.assertTrue(0.0 <= value <= 1.0, (frame, value))
