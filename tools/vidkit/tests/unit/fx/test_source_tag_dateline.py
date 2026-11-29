"""Unit tests for FX-19 SourceTag and FX-20 Dateline (VK-70)."""
import unittest

from vidkit.core import VidkitError
from vidkit.fx import Dateline, SOURCE_CATEGORIES, SourceTag


class TestSourceTagUnit(unittest.TestCase):
    def test_source_tag_valid_categories_and_defaults(self):
        """VK-70: all 4 source categories are supported and have appropriate default badges."""
        expected = {
            "testimony": "LỜI KỂ",
            "record": "HỒ SƠ",
            "photo": "ẢNH",
            "today": "NGÀY NAY",
        }
        for cat, badge in expected.items():
            tag = SourceTag(cat, "Archive citation", (1.0, 5.0), country="HOA KỲ")
            self.assertEqual(tag.category, cat)
            self.assertEqual(tag.badge, badge)
            self.assertEqual(tag.country, "HOA KỲ")
            self.assertEqual(tag.detail, "Archive citation")
            self.assertIn(badge, tag.text)
            self.assertIn("HOA KỲ", tag.text)
            self.assertIn("Archive citation", tag.text)

    def test_source_tag_category_case_insensitivity(self):
        tag = SourceTag("  RECORD  ", "Details", (0.0, 2.0))
        self.assertEqual(tag.category, "record")
        self.assertEqual(tag.badge, "HỒ SƠ")

    def test_source_tag_invalid_category_raises_vidkit_error(self):
        with self.assertRaises(VidkitError) as ctx:
            SourceTag("classified", "Secret memo", (0.0, 2.0))
        self.assertIn("source category must be one of", str(ctx.exception))
        self.assertIn("use one of:", ctx.exception.fix)

    def test_source_tag_badge_override(self):
        tag = SourceTag("record", "Declassified cable", (0.0, 2.0), badge="TÀI LIỆU")
        self.assertEqual(tag.badge, "TÀI LIỆU")
        self.assertIn("TÀI LIỆU", tag.text)

    def test_source_tag_amount_fading(self):
        tag = SourceTag("photo", "Photo 1964", (1.0, 3.0), edge=0.5)
        self.assertEqual(tag.amount(0.5), 0.0)
        self.assertEqual(tag.amount(1.0), 0.0)
        self.assertAlmostEqual(tag.amount(2.0), 1.0, places=2)
        self.assertEqual(tag.amount(3.0), 0.0)
        self.assertEqual(tag.amount(3.5), 0.0)

    def test_source_tag_zero_edge_and_no_panel_for_fixed_disclosure(self):
        """D-184 / EPIC-032E: edge=0 keeps tag 100% opaque from start to end; panel=False disables panel box."""
        tag = SourceTag("photo", "Minh họa nghệ thuật", (0.0, 12.0), badge="", edge=0.0, panel=False)
        self.assertEqual(tag.amount(0.0), 1.0)
        self.assertEqual(tag.amount(6.0), 1.0)
        self.assertEqual(tag.amount(12.0), 1.0)
        self.assertEqual(tag.badge, "")
        self.assertEqual(tag.static_spans[0].start, 0.0)
        self.assertEqual(tag.static_spans[0].end, 12.0)


class TestDatelineUnit(unittest.TestCase):
    def test_dateline_properties(self):
        """VK-70: dateline stores location and time text, span, default y and align."""
        dl = Dateline("VỊNH BẮC BỘ · ĐÊM 2 THÁNG 8, 1964", (0.0, 3.0))
        self.assertEqual(dl.text, "VỊNH BẮC BỘ · ĐÊM 2 THÁNG 8, 1964")
        from vidkit.core import Span
        self.assertEqual(dl.span, Span(0.0, 3.0))
        self.assertEqual(dl.fx_id, "FX-20")
        self.assertEqual(dl.title, "Dateline")

    def test_dateline_empty_text_raises_vidkit_error(self):
        with self.assertRaises(VidkitError) as ctx:
            Dateline("   ", (0.0, 2.0))
        self.assertIn("dateline text cannot be empty", str(ctx.exception))
        self.assertTrue(ctx.exception.fix)

    def test_dateline_invalid_align_raises_vidkit_error(self):
        with self.assertRaises(VidkitError) as ctx:
            Dateline("HÀ NỘI · 1972", (0.0, 2.0), align="right")
        self.assertIn("dateline align must be 'center' or 'left'", str(ctx.exception))

    def test_dateline_amount_fading(self):
        dl = Dateline("SÀI GÒN · 1975", (2.0, 6.0), edge=0.5)
        self.assertEqual(dl.amount(1.5), 0.0)
        self.assertEqual(dl.amount(2.0), 0.0)
        self.assertAlmostEqual(dl.amount(4.0), 1.0, places=2)
        self.assertEqual(dl.amount(6.0), 0.0)
        self.assertEqual(dl.amount(6.5), 0.0)
