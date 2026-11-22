"""Unit tests for FX-23 MiniMap (VK-75)."""
import unittest

from PIL import Image

from tests.fakes.doubles import FakeCamera
from vidkit.core import Picture, VidkitError
from vidkit.fx import MiniMap

WIDE = Picture(Image.new("RGB", (2000, 100), (90, 100, 90)), (0, 0, 0))


def make(camera=None, **kwargs):
    return MiniMap(camera or FakeCamera(left=1000, width=200), WIDE, kwargs.pop("span", (0.0, 4.0)), **kwargs)


class TestMiniMapUnit(unittest.TestCase):
    def test_vk_75_identity_and_text(self):
        """VK-75: the mini map is FX-23, a text overlay that moves with the camera; its text holds the labels."""
        mini = make(labels=("THÁI SƠN", "TẾ NAM"))
        self.assertEqual((mini.fx_id, mini.kind, mini.moving), ("FX-23", "text", True))
        self.assertIn("THÁI SƠN", mini.text)
        self.assertIn("TẾ NAM", mini.text)

    def test_vk_75_amount_fades_inside_the_span_only(self):
        """VK-75: invisible outside the span, fully visible in the middle (the owner's cards at 66 to 69 s need it off)."""
        mini = make(span=(1.0, 5.0))
        self.assertEqual((mini.amount(0.5), mini.amount(3.0), mini.amount(5.5)), (0.0, 1.0, 0.0))

    def test_vk_75_the_window_is_the_camera_crop_as_a_share_of_the_picture(self):
        """VK-75: a crop of 200 of 2000 picture pixels from 1000 is the window 0.5 to 0.6 of the strip, not flipped."""
        x0, x1 = make().window(0.0)
        self.assertAlmostEqual(x0, 0.5)
        self.assertAlmostEqual(x1, 0.6)

    def test_vk_75_the_window_follows_the_pan_in_either_direction(self):
        """VK-75: a pan to the left (the reading direction of the scroll) moves the window left; a pan to the right moves it right."""
        left = make(FakeCamera(left=1000, speed=-100, width=200))
        right = make(FakeCamera(left=1000, speed=100, width=200))
        self.assertLess(left.window(2.0)[0], left.window(0.0)[0])
        self.assertGreater(right.window(2.0)[0], right.window(0.0)[0])

    def test_vk_75_the_window_never_leaves_the_strip(self):
        """VK-75: a camera that looks past either end of the picture gives a window inside 0 to 1, still with some width."""
        for left in (-500.0, 1900.0):
            x0, x1 = make(FakeCamera(left=left, width=400)).window(0.0)
            self.assertTrue(0.0 <= x0 < x1 <= 1.0, (x0, x1))

    def test_vk_75_bad_input_is_a_vidkit_error_with_a_fix(self):
        """VK-75: a width or `top` outside the allowed range, or labels that are not two, is a VidkitError with a fix."""
        for kwargs in ({"width": 0.05}, {"width": 1.2}, {"top": 0.95}, {"labels": ("only one",)}, {"labels": "AB"}):
            with self.assertRaises(VidkitError) as cm:
                make(**kwargs)
            self.assertIn("fix:", str(cm.exception))

    def test_vk_75_a_picture_that_is_not_long_gives_an_error_instead_of_a_giant_strip(self):
        """VK-75: a square picture would make a strip taller than the share allowed; drawing says so with a fix."""
        from tests.fakes.doubles import make_ctx
        from vidkit.core import PillowCanvas
        square = MiniMap(FakeCamera(width=50), Picture(Image.new("RGB", (100, 100)), (0, 0, 0)), (0.0, 4.0))
        with self.assertRaises(VidkitError) as cm:
            square.draw(PillowCanvas((540, 960), (0, 0, 0)), 2.0, make_ctx())
        self.assertIn("fix:", str(cm.exception))

    def test_vk_75_a_fixed_view_marks_that_part_whatever_the_time(self):
        """VK-75: with `view` (picture pixels) and no camera the window is that part of the strip, full height, at every time; with neither camera nor view it is a VidkitError."""
        fixed = MiniMap(None, WIDE, (0.0, 4.0), view=(500, 700))
        self.assertEqual((fixed.window(0.0), fixed.window(3.0)), ((0.25, 0.35), (0.25, 0.35)))
        self.assertEqual(fixed._rows(1.0, (1080, 1920)), (0.0, 1.0))
        for kwargs in ({}, {"view": (700, 500)}, {"align": "middle"}):
            with self.assertRaises(VidkitError) as cm:
                MiniMap(None, WIDE, (0.0, 4.0), **kwargs)
            self.assertIn("fix:", str(cm.exception))

    def test_vk_75_align_places_the_strip_left_center_or_right(self):
        """VK-75: `align` shifts the strip to the left or right safe edge while `center` stays centered."""
        from tests.fakes.doubles import make_ctx
        ctx = make_ctx()
        left_x = make(width=0.2, align="left")._geometry((1080, 1920), ctx)[1].x0
        center_x = make(width=0.2, align="center")._geometry((1080, 1920), ctx)[1].x0
        right_x = make(width=0.2, align="right")._geometry((1080, 1920), ctx)[1].x0
        self.assertLess(left_x, center_x)
        self.assertLess(center_x, right_x)


if __name__ == "__main__":
    unittest.main()
