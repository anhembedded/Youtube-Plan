"""Module tests for FileFontSource role loading and Vietnamese diacritics (VK-68, CR-1, PRB-2)."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from vidkit.assets import FileFontSource, FontNotFound
from vidkit.core import FONT_ROLES


class TestFontRolesModule(unittest.TestCase):
    def test_file_font_source_loads_sans_by_default_for_all_roles(self):
        source = FileFontSource("BeVietnamPro")
        for role in FONT_ROLES:
            font = source.load_role(role, 24)
            self.assertEqual(font.size, 24)

    def test_file_font_source_loads_custom_roles_when_specified(self):
        source = FileFontSource(
            "BeVietnamPro",
            fonts={
                "serif": "SourceSerif4-Regular.ttf",
                "serif_semibold": "SourceSerif4-Semibold.ttf",
                "serif_italic": "SourceSerif4-It.ttf",
            },
        )
        for role in FONT_ROLES:
            font = source.load_role(role, 28)
            self.assertEqual(font.size, 28)

    def test_file_font_source_unknown_role_raises_font_not_found_with_fix(self):
        source = FileFontSource("BeVietnamPro")
        with self.assertRaises(FontNotFound) as ctx:
            source.load_role("nonexistent_role", 24)
        self.assertIn("nonexistent_role", str(ctx.exception))
        self.assertIn("sans", ctx.exception.fix)

    def test_file_font_source_missing_file_reports_searched_paths(self):
        source = FileFontSource("BeVietnamPro", fonts={"serif": "NeverExistedFont123.ttf"})
        with self.assertRaises(FontNotFound) as ctx:
            source.load_role("serif", 20)
        self.assertIn("NeverExistedFont123.ttf", str(ctx.exception))
        self.assertIn("searched:", ctx.exception.fix)

    def test_vietnamese_diacritics_render_in_all_five_styles_without_empty_glyphs(self):
        """CR-1, PRB-2: Every Vietnamese character in the test set has non-empty bounding box and mask across all 5 styles."""
        source = FileFontSource(
            "BeVietnamPro",
            fonts={
                "serif": "SourceSerif4-Regular.ttf",
                "serif_semibold": "SourceSerif4-Semibold.ttf",
                "serif_italic": "SourceSerif4-It.ttf",
            },
        )
        sample = "ệ ữ ằ ẳ ẵ ặ ỷ Đ Ơ Ư".split()
        for role in FONT_ROLES:
            font = source.load_role(role, 32)
            for ch in sample:
                bbox = font.getbbox(ch)
                mask = font.getmask(ch)
                self.assertGreater(bbox[2], bbox[0], f"role {role} character {ch} has empty width bbox {bbox}")
                self.assertGreater(bbox[3], bbox[1], f"role {role} character {ch} has empty height bbox {bbox}")
                self.assertIsNotNone(mask.getbbox(), f"role {role} character {ch} has empty mask")

    def test_file_font_source_searches_niche_dir_when_provided(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            # Copy a font into the niche directory under a custom name
            real_font = Path("Docs/Resources/Fonts/BeVietnamPro-Regular.ttf").resolve()
            if not real_font.is_file():
                for p in Path(__file__).resolve().parents:
                    candidate = p / "Docs" / "Resources" / "Fonts" / "BeVietnamPro-Regular.ttf"
                    if candidate.is_file():
                        real_font = candidate
                        break
            custom_font = tmp_path / "NicheCustomFont.ttf"
            custom_font.write_bytes(real_font.read_bytes())
            source = FileFontSource("BeVietnamPro", fonts={"serif": "NicheCustomFont.ttf"}, niche_dir=tmp_path)
            font = source.load_role("serif", 22)
            self.assertEqual(font.size, 22)
