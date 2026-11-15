"""Module tests for FX-21 EndCard (VK-73, CR-1, CR-2)."""
import unittest

from tests.fakes.doubles import make_ctx
from vidkit.core import PillowCanvas, Theme
from vidkit.fx import EndCard

FIELDS = [("Tác giả", "Vương Huy"), ("Niên đại", "khoảng 1698"), ("Chất liệu", "Mực và màu trên lụa"), ("Số hiệu", "1979.5a–d")]


def card(**kw):
    return EndCard("Nam tuần đồ", (0.0, 4.0), eyebrow="Hồ sơ bảo tàng", subtitle="Cuộc tuần phương Nam", fields=FIELDS, museum="The Metropolitan Museum of Art",
                   credit="Nghiên cứu và biên tập: Objects of Asia", promise="Thà để ngỏ một câu hỏi", follow="Follow Objects of Asia", **kw)


class TestEndCardModule(unittest.TestCase):
    def test_vk_73_cr1_the_card_draws_inside_both_frame_shapes(self):
        """VK-73, CR-1: on a vertical and a horizontal frame the card (with its Follow bar) lies inside the frame and changes pixels."""
        ctx = make_ctx(Theme(card_style="label", paper=(243, 240, 233), ink=(31, 31, 33)))
        for size in ((1080, 1920), (1920, 1080)):
            canvas = PillowCanvas(size, (120, 120, 120))
            before = canvas.image.tobytes()
            c = card()
            c.draw(canvas, 2.0, ctx)
            rect = c.bounds(2.0, ctx, size)
            self.assertNotEqual(before, canvas.image.tobytes())
            self.assertTrue(0 <= rect.x0 < rect.x1 <= size[0] and 0 <= rect.y0 < rect.y1 <= size[1], f"{rect} outside {size}")

    def test_vk_73_cr1_a_second_card_with_other_fields_is_taller(self):
        """VK-73: more fields give a taller card, so the layout follows the content."""
        ctx = make_ctx()
        few = EndCard("T", (0.0, 4.0), fields=FIELDS[:1]).bounds(2.0, ctx, (1080, 1920))
        many = EndCard("T", (0.0, 4.0), fields=FIELDS).bounds(2.0, ctx, (1080, 1920))
        self.assertGreater(many.y1 - many.y0, few.y1 - few.y0)

    def test_vk_73_cr2_no_bounds_outside_the_span(self):
        """VK-73: no bounds when the card is not shown."""
        self.assertIsNone(card().bounds(9.0, make_ctx(), (1080, 1920)))
