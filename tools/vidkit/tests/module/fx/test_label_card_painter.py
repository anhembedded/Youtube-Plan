"""Module tests for LabelCardPainter and card style switching (VK-69, CR-1, CR-2)."""
from __future__ import annotations

import unittest

from tests.fakes.doubles import make_ctx
from vidkit.core import PillowCanvas, Theme
from vidkit.fx import CardLine, InfoCard, LabelCardPainter, PanelCardPainter, QuestionCard, TwoLayerCard


class TestLabelCardPainter(unittest.TestCase):
    def test_theme_card_style_selects_painter_automatically(self):
        """VK-69: InfoCard, QuestionCard, TwoLayerCard select LabelCardPainter when theme.card_style is 'label'."""
        lines = [CardLine("FIG. 2", "accent"), CardLine("Tiêu đề nhãn", "title"), CardLine("Nội dung", "body")]
        panel_ctx = make_ctx(Theme(card_style="panel"))
        label_ctx = make_ctx(Theme(card_style="label"))

        for card_cls in (InfoCard, QuestionCard, TwoLayerCard):
            card = card_cls(lines, (0.0, 3.0))
            self.assertIsInstance(card._get_painter(panel_ctx), PanelCardPainter)
            self.assertIsInstance(card._get_painter(label_ctx), LabelCardPainter)

    def test_explicit_painter_overrides_theme(self):
        """VK-69: Explicit painter passed in constructor takes precedence over theme."""
        lines = ["Explicit Painter"]
        painter = LabelCardPainter()
        card = InfoCard(lines, (0.0, 2.0), painter=painter)
        panel_ctx = make_ctx(Theme(card_style="panel"))
        self.assertIs(card._get_painter(panel_ctx), painter)

    def test_minimum_font_sizes_satisfy_cr2(self):
        """CR-2: Text inside label card is >= 40 px in vertical 1080x1920 and >= 28 px in horizontal 1920x1080."""
        painter = LabelCardPainter()
        ctx = make_ctx(Theme(card_style="label"))
        lines = [
            CardLine("NHÃN NHỎ", "accent"),
            CardLine("Tiêu Đề", "title"),
            CardLine("Dòng Đậm", "strong"),
            CardLine("Dòng Thường", "body"),
        ]
        # Vertical 1080x1920
        vert_rows = painter._rows((1080, 1920), ctx, lines, size=44)
        for role, text, font, h, w in vert_rows:
            self.assertGreaterEqual(font.size, 40, f"vertical role {role} font size {font.size} < 40")

        # Horizontal 1920x1080
        horiz_rows = painter._rows((1920, 1080), ctx, lines, size=30)
        for role, text, font, h, w in horiz_rows:
            self.assertGreaterEqual(font.size, 28, f"horizontal role {role} font size {font.size} < 28")

    def test_label_card_appearance_features(self):
        """VK-69: LabelCardPainter paints paper background, left accent stripe, and rule."""
        theme = Theme(
            card_style="label",
            panel_opacity=1.0,
            paper=(243, 240, 233),
            ink=(31, 31, 33),
            accent=(206, 175, 91),
            accent_deep=(150, 122, 52),
            rule=(120, 120, 118),
            rule_weight=2,
            caps_tracking=0.15,
        )
        ctx = make_ctx(theme)
        card = InfoCard([
            CardLine("FIG. 2", "accent"),
            CardLine("BẢN ĐỒ TUẦN DU", "title"),
            CardLine("", "rule"),
            CardLine("Bảo tàng Cố cung Bắc Kinh", "body"),
        ], (0.0, 3.0), y=0.5)

        size = (1080, 1920)
        canvas = PillowCanvas(size, (50, 50, 50))
        card.draw(canvas, 1.5, ctx)
        img = canvas.image.convert("RGB")
        box = card.bounds(1.5, ctx, size)

        # Check that paper colour is present inside the card box
        pixels = img.load()
        cx, cy = (box.x0 + box.x1) // 2, (box.y0 + box.y1) // 2
        # Near center should have paper background
        center_pixel = pixels[cx, cy]
        self.assertEqual(center_pixel, theme.paper)

        # Check that accent stripe colour is present near left edge
        stripe_pixel = pixels[box.x0 + 2, cy]
        self.assertEqual(stripe_pixel, theme.accent)
