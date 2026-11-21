"""Module tests: FX-06 side by side (`layout` "columns") and FX-24 marks inside it (VK-58, VK-13; AMN-13 long/en shots S04, S51, S73, 2026-11-21)."""
from __future__ import annotations

import unittest

from PIL import Image, ImageChops

from tests.fakes.doubles import make_ctx, make_picture
from vidkit.core import PaddedLanczosSampler, PillowCanvas, Theme, VidkitError
from vidkit.fx import HighlightMark, SplitCompare

SIZE, SPAN = (960, 540), (1.0, 9.0)
THEME = Theme(reference_width=1920, reference_height=1080, safe_left=150, safe_right=1770)
RED, BLUE = (200, 40, 40), (40, 40, 200)
PIC_A = make_picture(2000, 1300, rect=(500, 100, 950, 575), colour=RED)
PIC_B = make_picture(2000, 1300, rect=(300, 100, 750, 575), colour=BLUE)
BOXES = ((500, 100, 950, 575), (300, 100, 750, 575))
SETTLED = SPAN[0] + 2.0


def make(layout="columns", **kw) -> SplitCompare:
    return SplitCompare(PIC_A, PIC_B, BOXES[0], BOXES[1], PaddedLanczosSampler(), "A | B", SPAN, layout=layout, margin=1.45, **kw)


def frame(layer, t: float) -> Image.Image:
    canvas = PillowCanvas(SIZE, (18, 22, 26))
    layer.draw(canvas, t, make_ctx(THEME))
    return canvas.image.convert("RGB")


def near(a, b, tol=60) -> bool:
    return all(abs(x - y) <= tol for x, y in zip(a, b))


class TestSplitColumns(unittest.TestCase):
    def test_vk_58_the_pictures_sit_side_by_side_each_in_its_own_half(self):
        """VK-58: with `layout` "columns" the first picture fills the left half and the second the right half, with a vertical divider between them."""
        shot = frame(make(), SETTLED)
        self.assertTrue(near(shot.getpixel((SIZE[0] // 4, SIZE[1] // 2)), RED), shot.getpixel((SIZE[0] // 4, SIZE[1] // 2)))
        self.assertTrue(near(shot.getpixel((3 * SIZE[0] // 4, SIZE[1] // 2)), BLUE), shot.getpixel((3 * SIZE[0] // 4, SIZE[1] // 2)))
        self.assertTrue(near(shot.getpixel((SIZE[0] // 2, 20)), THEME.accent, 30), "no divider at the middle of the frame")

    def test_vk_58_the_rows_layout_is_the_default(self):
        """VK-58: without `layout` the pictures stay one above the other (the first look)."""
        shot = frame(make(layout="rows"), SETTLED)
        self.assertTrue(near(shot.getpixel((SIZE[0] // 2, SIZE[1] // 4)), RED))
        self.assertTrue(near(shot.getpixel((SIZE[0] // 2, 3 * SIZE[1] // 4)), BLUE))
        default = SplitCompare(PIC_A, PIC_B, BOXES[0], BOXES[1], PaddedLanczosSampler(), "A | B", SPAN, margin=1.45)
        self.assertEqual(frame(default, SETTLED).tobytes(), shot.tobytes())

    def test_vk_58_both_halves_keep_one_scale_with_real_widths(self):
        """VK-58: `real_widths` still gives one frame scale (pixels per centimetre) in the two side-by-side halves."""
        a, b = make(real_widths=(30.0, 15.0)).pixels_per_cm(SETTLED, SIZE)
        self.assertAlmostEqual(a, b, places=6)

    def test_vk_58_a_label_and_its_line_stay_inside_their_own_half(self):
        """VK-58: with `labels` each measuring line and label is drawn inside its own half and clear of the divider."""
        plain, labelled = frame(make(), SETTLED), frame(make(labels=("LEFT LABEL", "RIGHT LABEL")), SETTLED)
        diff = ImageChops.difference(plain, labelled).convert("L").point(lambda v: 255 if v > 40 else 0)
        mid = SIZE[0] // 2
        left, right = diff.crop((0, 0, mid, SIZE[1])).getbbox(), diff.crop((mid, 0, SIZE[0], SIZE[1])).getbbox()
        self.assertIsNotNone(left)
        self.assertIsNotNone(right)
        self.assertLessEqual(left[2], mid - 10)
        self.assertGreaterEqual(right[0] + mid, mid + 10)

    def test_vk_58_the_halves_slide_in_from_their_own_sides(self):
        """VK-58: at the start of a slow slide the pictures are still off to their own sides, so the middle of the frame shows the background."""
        shot = frame(make(slide=1.0, reveal_under=False), SPAN[0] + 0.05)
        self.assertEqual(shot.getpixel((SIZE[0] // 2 - 30, SIZE[1] // 2)), (18, 22, 26))

    def test_vk_58_a_bad_layout_is_a_vidkit_error_with_a_fix(self):
        """VK-58: an unknown `layout` is a VidkitError that says how to fix it."""
        with self.assertRaises(VidkitError) as cm:
            make(layout="diagonal")
        self.assertIn("fix:", str(cm.exception))


class TestSplitMarks(unittest.TestCase):
    @staticmethod
    def mark(on: int, start=0.5, until=None, kind="box") -> tuple[int, HighlightMark]:
        return on, HighlightMark(BOXES[on], start=SPAN[0] + start, until=until, kind=kind, grow=0.0)

    def test_vk_58_a_mark_draws_only_in_its_own_half_and_only_while_active(self):
        """VK-58 and FX-24: a mark of the second picture (`on` 1) is drawn over that picture's box in the right half, from its start; the left half does not change."""
        t = SPAN[0] + 3.0
        base, marked = frame(make(), t), frame(make(marks=[self.mark(1, start=0.5)]), t)
        mid = SIZE[0] // 2
        self.assertEqual(base.crop((0, 0, mid - 4, SIZE[1])).tobytes(), marked.crop((0, 0, mid - 4, SIZE[1])).tobytes())
        self.assertNotEqual(base.crop((mid, 0, SIZE[0], SIZE[1])).tobytes(), marked.crop((mid, 0, SIZE[0], SIZE[1])).tobytes())
        early = frame(make(marks=[self.mark(1, start=2.9)]), SPAN[0] + 2.5)
        self.assertEqual(frame(make(), SPAN[0] + 2.5).tobytes(), early.tobytes())

    def test_vk_58_marks_work_in_the_rows_layout_too(self):
        """VK-58: a mark of the first picture in the rows layout changes only the upper half."""
        t, half = SPAN[0] + 3.0, SIZE[1] // 2
        base, marked = frame(make("rows"), t), frame(make("rows", marks=[self.mark(0)]), t)
        self.assertNotEqual(base.crop((0, 0, SIZE[0], half - 6)).tobytes(), marked.crop((0, 0, SIZE[0], half - 6)).tobytes())
        self.assertEqual(base.crop((0, half + 6, SIZE[0], SIZE[1])).tobytes(), marked.crop((0, half + 6, SIZE[0], SIZE[1])).tobytes())

    def test_vk_58_a_mark_for_a_third_picture_is_a_vidkit_error(self):
        """VK-58: `on` other than 0 or 1 is a VidkitError with a fix."""
        with self.assertRaises(VidkitError) as cm:
            make(marks=[(2, HighlightMark((0, 0, 10, 10)))])
        self.assertIn("fix:", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
