"""Shared contract test for CardStyle implementations (VK-47, PRB-9, EPIC-016G)."""
from __future__ import annotations

import unittest

from tests.contracts import check_samples
from vidkit.core import Theme
from vidkit.fx import CardStyle, LabelCardStyle, PanelCardStyle

SAMPLES = {
    PanelCardStyle: lambda: PanelCardStyle(),
    LabelCardStyle: lambda: LabelCardStyle(),
}


class TestCardStyleContract(unittest.TestCase):
    def test_every_card_style_satisfies_contract(self):
        """VK-47, PRB-9, EPIC-016G: every CardStyle returns valid RGB tuples, non-negative stripe width, and a font role."""
        theme = Theme()
        for cls, style in check_samples(self, CardStyle, SAMPLES):
            with self.subTest(cls.__name__):
                for col in (style.fill(theme), style.outline(theme), style.ink(theme), style.accent(theme)):
                    self.assertIsInstance(col, tuple)
                    self.assertEqual(len(col), 3)
                    self.assertTrue(all(0 <= c <= 255 for c in col))
                self.assertGreaterEqual(style.stripe_width(1.0), 0)
                self.assertIn(style.detail_font_role(), ("sans", "serif", "sans_bold", "serif_semibold"))
