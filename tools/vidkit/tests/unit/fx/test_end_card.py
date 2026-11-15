"""Unit tests for FX-21 EndCard (VK-73)."""
import unittest

from vidkit.core import VidkitError
from vidkit.fx import EndCard


class TestEndCardUnit(unittest.TestCase):
    def test_vk_73_identity_and_text(self):
        """VK-73: the end card is FX-21, a text overlay; its text holds every part given."""
        card = EndCard("Nam tuần đồ", (0.0, 4.0), eyebrow="Hồ sơ", fields=[("Tác giả", "Vương Huy")], museum="The Met", promise="Thà để ngỏ", follow="Follow")
        self.assertEqual((card.fx_id, card.kind), ("FX-21", "text"))
        for part in ("Nam tuần đồ", "Hồ sơ", "Tác giả Vương Huy", "The Met", "Thà để ngỏ", "Follow"):
            self.assertIn(part, card.text)

    def test_vk_73_amount_fades_inside_the_span_only(self):
        """VK-73: invisible outside the span, fully visible in the middle."""
        card = EndCard("T", (1.0, 5.0))
        self.assertEqual((card.amount(0.5), card.amount(3.0)), (0.0, 1.0))

    def test_vk_73_bad_input_is_a_vidkit_error(self):
        """VK-73: an empty title or a `bottom` outside 0.3 to 1 is a VidkitError with a fix."""
        for kwargs in ({"title": " "}, {"title": "T", "bottom": 0.1}):
            with self.assertRaises(VidkitError) as cm:
                EndCard(span=(0.0, 1.0), **kwargs)
            self.assertIn("fix:", str(cm.exception))
