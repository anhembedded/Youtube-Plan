"""Unit tests for FX-22 ObjectCaption (VK-74)."""
import unittest

from vidkit.core import VidkitError
from vidkit.fx import ObjectCaption


class TestObjectCaptionUnit(unittest.TestCase):
    def test_vk_74_identity_and_text(self):
        """VK-74: the caption is FX-22, a text overlay; its text holds the name and every line."""
        caption = ObjectCaption("Nam tuần đồ", (0.0, 4.0), lines=["Bảo tàng Metropolitan, New York", "Số hiệu 1979.5a–d"])
        self.assertEqual((caption.fx_id, caption.kind), ("FX-22", "text"))
        for part in ("Nam tuần đồ", "Bảo tàng Metropolitan, New York", "Số hiệu 1979.5a–d"):
            self.assertIn(part, caption.text)

    def test_vk_74_amount_fades_inside_the_span_only(self):
        """VK-74: invisible outside the span, fully visible in the middle."""
        caption = ObjectCaption("T", (1.0, 5.0))
        self.assertEqual((caption.amount(0.5), caption.amount(3.0)), (0.0, 1.0))

    def test_vk_74_bad_input_is_a_vidkit_error(self):
        """VK-74: an empty name or a `top` outside 0.02 to 0.9 is a VidkitError with a fix."""
        for kwargs in ({"name": " "}, {"name": "T", "top": 0.95}):
            with self.assertRaises(VidkitError) as cm:
                ObjectCaption(span=(0.0, 1.0), **kwargs)
            self.assertIn("fix:", str(cm.exception))
