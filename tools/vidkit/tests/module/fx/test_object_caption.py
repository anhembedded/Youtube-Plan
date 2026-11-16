"""Module tests for FX-22 ObjectCaption (VK-74, CR-1, CR-2)."""
import unittest

from tests.fakes.doubles import make_ctx
from vidkit.core import PillowCanvas
from vidkit.fx import ObjectCaption

LINES = ["Bảo tàng Metropolitan, New York", "Số hiệu 1979.5a–d · Ảnh từ bảo tàng"]


class TestObjectCaptionModule(unittest.TestCase):
    def test_vk_74_cr1_the_caption_draws_at_the_left_inside_both_frame_shapes(self):
        """VK-74, CR-1: on a vertical and a horizontal frame the caption lies inside the frame, starts at the left margin and stays in the left part of the frame."""
        ctx = make_ctx()
        for size in ((1080, 1920), (1920, 1080)):
            canvas = PillowCanvas(size, (120, 120, 120))
            before = canvas.image.tobytes()
            caption = ObjectCaption("Nam tuần đồ", (0.0, 4.0), lines=LINES)
            caption.draw(canvas, 2.0, ctx)
            rect = caption.bounds(2.0, ctx, size)
            self.assertNotEqual(before, canvas.image.tobytes())
            self.assertTrue(0 <= rect.x0 < rect.x1 <= size[0] and 0 <= rect.y0 < rect.y1 <= size[1], f"{rect} outside {size}")
            self.assertLess(rect.x0, size[0] * 0.15)
            self.assertLess(rect.x1, size[0] * 0.95)

    def test_vk_74_cr1_more_lines_make_it_taller(self):
        """VK-74: the layout follows the content: another line adds height."""
        ctx = make_ctx()
        one = ObjectCaption("T", (0.0, 4.0), lines=LINES[:1]).bounds(2.0, ctx, (1080, 1920))
        two = ObjectCaption("T", (0.0, 4.0), lines=LINES).bounds(2.0, ctx, (1080, 1920))
        self.assertGreater(two.y1 - two.y0, one.y1 - one.y0)

    def test_vk_74_cr2_a_long_line_wraps_inside_the_frame_and_nothing_shows_outside_the_span(self):
        """VK-74: a very long line wraps and still ends inside the frame; no bounds when the caption is not shown."""
        ctx = make_ctx()
        long = ObjectCaption("Nam tuần đồ", (0.0, 4.0), lines=["Bảo tàng Metropolitan " * 6])
        rect = long.bounds(2.0, ctx, (1080, 1920))
        self.assertLessEqual(rect.x1, 1080)
        self.assertIsNone(long.bounds(9.0, ctx, (1080, 1920)))
