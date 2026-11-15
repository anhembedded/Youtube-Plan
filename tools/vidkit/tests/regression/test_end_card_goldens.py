"""Regression test for the FX-21 EndCard golden frames (VK-29, VK-73, CR-1)."""
from __future__ import annotations

import unittest
from pathlib import Path

from PIL import Image

from vidkit.assets import FileFontSource
from vidkit.core import Ctx, PillowCanvas, PillowTextRenderer, Theme
from vidkit.fx import EndCard
from vidkit.project import ConsoleReporter

GOLDEN_DIR = Path(__file__).parent / "golden" / "end_card"


def _ctx() -> Ctx:
    theme = Theme(background=(171, 171, 171), paper=(243, 240, 233), ink=(31, 31, 33), accent=(206, 175, 91), accent_deep=(150, 122, 52), rule=(120, 120, 118),
                  card_style="label", corner_radius=0, panel_opacity=1.0, pulse=False)
    fonts = FileFontSource("BeVietnamPro", fonts={"sans": "BeVietnamPro-Regular.ttf", "sans_bold": "BeVietnamPro-Bold.ttf", "serif": "SourceSerif4-Regular.ttf",
                                                  "serif_semibold": "SourceSerif4-Semibold.ttf", "serif_italic": "SourceSerif4-It.ttf"})
    return Ctx(theme, fonts, ConsoleReporter(), PillowTextRenderer())


def _card() -> EndCard:
    return EndCard("Nam tuần đồ, cuộn ba", (0.0, 4.0), eyebrow="Hồ sơ bảo tàng", subtitle="Cuộc tuần phương Nam của hoàng đế Khang Hy, 1689",
                   fields=[("Tác giả", "Vương Huy"), ("Niên đại", "khoảng 1698"), ("Chất liệu", "Mực và màu trên lụa"), ("Cao", "67,9 cm"), ("Số hiệu", "1979.5a–d")],
                   museum="The Metropolitan Museum of Art", credit="Nghiên cứu & biên tập: Objects of Asia · Giọng đọc: AI",
                   promise="Thà để ngỏ một câu hỏi còn hơn đưa ra câu trả lời mà bằng chứng không bảo vệ được.", follow="Follow Objects of Asia")


class TestEndCardGoldenFrames(unittest.TestCase):
    def test_vertical_end_card_matches_golden_exactly(self):
        """VK-29, VK-73, CR-1: the vertical (1080 x 1920) end card matches its golden bytes."""
        canvas = PillowCanvas((1080, 1920), (171, 171, 171))
        _card().draw(canvas, 2.0, _ctx())
        self.assertEqual(canvas.image.convert("RGB").tobytes(), Image.open(GOLDEN_DIR / "vertical.png").convert("RGB").tobytes())

    def test_horizontal_end_card_matches_golden_exactly(self):
        """VK-29, VK-73, CR-1: the horizontal (1920 x 1080) end card matches its golden bytes."""
        canvas = PillowCanvas((1920, 1080), (171, 171, 171))
        _card().draw(canvas, 2.0, _ctx())
        self.assertEqual(canvas.image.convert("RGB").tobytes(), Image.open(GOLDEN_DIR / "horizontal.png").convert("RGB").tobytes())
