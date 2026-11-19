"""Regression tests for FX-19 SourceTag and FX-20 Dateline golden frames (VK-29, VK-70)."""
from __future__ import annotations

import unittest
from pathlib import Path

from PIL import Image

from vidkit.assets import FileFontSource
from vidkit.core import Ctx, PillowCanvas, PillowTextRenderer, Theme
from vidkit.fx import Dateline, LabelCardStyle, SourceTag
from vidkit.project import ConsoleReporter

TAG_DIR = Path(__file__).parent / "golden" / "source_tag"
DL_DIR = Path(__file__).parent / "golden" / "dateline"


def _make_ctx() -> Ctx:
    theme = Theme(
        card_style="label",
        panel_opacity=1.0,
        paper=(228, 223, 211),
        ink=(28, 27, 25),
        source_testimony=(36, 59, 85),
        source_record=(140, 74, 47),
        source_photo=(70, 68, 62),
        source_today=(84, 102, 86),
        rule=(120, 116, 106),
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


class TestSourceTagDatelineGoldenFrames(unittest.TestCase):
    def test_source_tag_testimony_matches_golden_exactly(self):
        """VK-29, VK-70: Vertical source tag (testimony) matches golden bytes exactly."""
        ctx = _make_ctx()
        canvas = PillowCanvas((1080, 1920), (180, 180, 180))
        SourceTag("testimony", "Đại tá Lê Hải Triều, phỏng vấn 1989", (0.0, 3.0), country="VIỆT NAM", style=LabelCardStyle()).draw(canvas, 1.5, ctx)
        golden = Image.open(TAG_DIR / "testimony.png")
        self.assertEqual(canvas.image.tobytes(), golden.tobytes())

    def test_source_tag_record_matches_golden_exactly(self):
        """VK-29, VK-70: Vertical source tag (record) matches golden bytes exactly."""
        ctx = _make_ctx()
        canvas = PillowCanvas((1080, 1920), (180, 180, 180))
        SourceTag("record", "NARA Record Group 472 · Nhật ký hành quân", (0.0, 3.0), country="HOA KỲ", style=LabelCardStyle()).draw(canvas, 1.5, ctx)
        golden = Image.open(TAG_DIR / "record.png")
        self.assertEqual(canvas.image.tobytes(), golden.tobytes())

    def test_source_tag_photo_matches_golden_exactly(self):
        """VK-29, VK-70: Vertical source tag (photo) matches golden bytes exactly."""
        ctx = _make_ctx()
        canvas = PillowCanvas((1080, 1920), (180, 180, 180))
        SourceTag("photo", "Hải quân Mỹ · Trung tâm Lịch sử Hải quân", (0.0, 3.0), country="HOA KỲ", style=LabelCardStyle()).draw(canvas, 1.5, ctx)
        golden = Image.open(TAG_DIR / "photo.png")
        self.assertEqual(canvas.image.tobytes(), golden.tobytes())

    def test_source_tag_today_matches_golden_exactly(self):
        """VK-29, VK-70: Vertical source tag (today) matches golden bytes exactly."""
        ctx = _make_ctx()
        canvas = PillowCanvas((1080, 1920), (180, 180, 180))
        SourceTag("today", "Hiện trường đảo Hòn Nẹ · Khảo sát 2024", (0.0, 3.0), country="VIỆT NAM", style=LabelCardStyle()).draw(canvas, 1.5, ctx)
        golden = Image.open(TAG_DIR / "today.png")
        self.assertEqual(canvas.image.tobytes(), golden.tobytes())

    def test_dateline_vertical_matches_golden_exactly(self):
        """VK-29, VK-70: Vertical dateline matches golden bytes exactly."""
        ctx = _make_ctx()
        canvas = PillowCanvas((1080, 1920), (180, 180, 180))
        Dateline("VỊNH BẮC BỘ · ĐÊM 2 THÁNG 8, 1964", (0.0, 3.0), align="center", style=LabelCardStyle()).draw(canvas, 1.5, ctx)
        golden = Image.open(DL_DIR / "vertical.png")
        self.assertEqual(canvas.image.tobytes(), golden.tobytes())

    def test_dateline_horizontal_matches_golden_exactly(self):
        """VK-29, VK-70: Horizontal dateline matches golden bytes exactly."""
        ctx = _make_ctx()
        canvas = PillowCanvas((1920, 1080), (180, 180, 180))
        Dateline("HÀ NỘI · THÁNG 12, 1972", (0.0, 3.0), align="center", style=LabelCardStyle()).draw(canvas, 1.5, ctx)
        golden = Image.open(DL_DIR / "horizontal.png")
        self.assertEqual(canvas.image.tobytes(), golden.tobytes())
