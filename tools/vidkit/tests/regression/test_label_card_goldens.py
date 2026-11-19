"""Regression test for museum label card golden frames (VK-29, VK-69, CR-1)."""
from __future__ import annotations

import unittest
from pathlib import Path

from PIL import Image

from vidkit.assets import FileFontSource
from vidkit.core import Ctx, PillowCanvas, PillowTextRenderer, Theme
from vidkit.fx import CardLine, InfoCard, LabelCardPainter, QuestionCard, TwoLayerCard
from vidkit.project import ConsoleReporter

GOLDEN_DIR = Path(__file__).parent / "golden" / "label_card"


def _make_ctx() -> Ctx:
    theme = Theme(
        card_style="label",
        panel_opacity=1.0,
        paper=(243, 240, 233),
        ink=(31, 31, 33),
        accent=(206, 175, 91),
        accent_deep=(150, 122, 52),
        rule=(120, 120, 118),
        rule_weight=2,
        caps_tracking=0.12,
    )
    fonts = FileFontSource(
        "BeVietnamPro",
        fonts={
            "serif": "SourceSerif4-Regular.ttf",
            "serif_semibold": "SourceSerif4-Semibold.ttf",
            "serif_italic": "SourceSerif4-It.ttf",
        },
    )
    return Ctx(theme, fonts, ConsoleReporter(), PillowTextRenderer())


class TestLabelCardGoldenFrames(unittest.TestCase):
    def test_horizontal_info_card_matches_golden_exactly(self):
        """CR-1, VK-69: Horizontal info card (1920x1080) matches golden bytes exactly."""
        canvas = PillowCanvas((1920, 1080), (171, 171, 171))
        lines = [
            CardLine("FIG. 2", "accent"),
            CardLine("Từ bản nháp đến cuộn lụa", "title"),
            CardLine("", "rule"),
            CardLine("Ba bước theo dự án của Bảo tàng Metropolitan và Đại học Columbia.", "body"),
        ]
        card = InfoCard(lines, (0.0, 4.0), y=0.35, size=32, painter=LabelCardPainter())
        card.draw(canvas, 2.0, _make_ctx())
        expected = Image.open(GOLDEN_DIR / "horizontal_info.png").convert("RGB")
        self.assertEqual(canvas.image.convert("RGB").tobytes(), expected.tobytes())

    def test_horizontal_end_card_matches_golden_exactly(self):
        """CR-1, VK-69: Horizontal end card (1920x1080) matches golden bytes exactly."""
        canvas = PillowCanvas((1920, 1080), (171, 171, 171))
        lines = [
            CardLine("CÀN LONG NAM TUẦN ĐỒ", "title"),
            CardLine("Cuộn ba: Đèo Mã Yên đến Đền Thái Sơn · Bảo tàng Metropolitan", "body"),
        ]
        card = TwoLayerCard(lines, (0.0, 4.0), y=0.5, size=34, painter=LabelCardPainter())
        card.draw(canvas, 2.0, _make_ctx())
        expected = Image.open(GOLDEN_DIR / "horizontal_end.png").convert("RGB")
        self.assertEqual(canvas.image.convert("RGB").tobytes(), expected.tobytes())

    def test_vertical_card_matches_golden_exactly(self):
        """CR-1, VK-69: Vertical question card (1080x1920) matches golden bytes exactly."""
        canvas = PillowCanvas((1080, 1920), (171, 171, 171))
        lines = [
            CardLine("CÂU HỎI LỊCH SỬ", "accent"),
            CardLine("Tại sao cuộn ba lại rơi vào tay một gia đình ở Paris?", "title"),
            CardLine("", "rule"),
            CardLine("Hồ sơ bảo tàng không ghi chép suốt gần ba trăm năm.", "body"),
        ]
        card = QuestionCard(lines, (0.0, 4.0), y=0.5, size=48, painter=LabelCardPainter())
        card.draw(canvas, 2.0, _make_ctx())
        expected = Image.open(GOLDEN_DIR / "vertical.png").convert("RGB")
        self.assertEqual(canvas.image.convert("RGB").tobytes(), expected.tobytes())
