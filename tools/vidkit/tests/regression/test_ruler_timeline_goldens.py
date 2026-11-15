"""Regression tests for FX-15 RulerTimeline golden frames (VK-29, VK-71, CR-1)."""
from __future__ import annotations

import unittest
from pathlib import Path

from PIL import Image

from vidkit.assets import FileFontSource
from vidkit.core import Ctx, PillowCanvas, PillowTextRenderer, Theme
from vidkit.fx import RulerTimeline
from vidkit.project import ConsoleReporter

GOLDEN_DIR = Path(__file__).parent / "golden" / "ruler_timeline"


def _make_ctx() -> Ctx:
    theme = Theme(
        card_style="label",
        panel_opacity=0.95,
        paper=(228, 223, 211),
        ink=(28, 27, 25),
        accent=(196, 154, 70),
        accent_deep=(140, 105, 40),
        rule=(180, 175, 160),
        rule_weight=2,
        corner_radius=12,
        caps_tracking=0.12,
    )
    fonts = FileFontSource(
        "BeVietnamPro",
        fonts={
            "serif": "SourceSerif4-Regular.ttf",
            "serif_semibold": "SourceSerif4-Semibold.ttf",
            "serif_italic": "SourceSerif4-It.ttf",
            "serif_bold": "SourceSerif4-Bold.ttf",
        },
    )
    return Ctx(theme, fonts, ConsoleReporter(), PillowTextRenderer())


class TestRulerTimelineGoldenFrames(unittest.TestCase):
    def test_vk_71_ruler_timeline_silence_matches_golden_exactly(self):
        """VK-29, VK-71, CR-1: Ruler timeline sample A (silence of the record) matches golden bytes exactly."""
        ctx = _make_ctx()
        events = [
            {"year": 1698, "label": "KHOẢNG 1698", "note": "niên đại cuộn ba (Vương Huy)", "level": 0},
            {"year": 1979, "label": "1979", "note": "Met mua cuộn ba", "level": 0, "side": "r"},
        ]
        silences = [{"start": 1698, "end": 1979, "label": "1698 đến 1979: hồ sơ không nói ai đã giữ cuộn tranh"}]
        ruler = RulerTimeline(
            (0.0, 4.0), 1680, 1780,
            fig="FIG. 3", title="Cuộn ba và khoảng im lặng của hồ sơ",
            footer="OBJECTS OF ASIA", events=events, silences=silences,
            scale_break={"after": 1780, "resume": 1970}
        )
        canvas = PillowCanvas((1920, 1080), (242, 239, 233))
        ruler.draw(canvas, 2.0, ctx)
        golden = Image.open(GOLDEN_DIR / "timeline_silence.png")
        self.assertEqual(canvas.image.tobytes(), golden.tobytes())

    def test_vk_71_ruler_timeline_two_sets_matches_golden_exactly(self):
        """VK-29, VK-71, CR-1: Ruler timeline sample B (two tour sets) matches golden bytes exactly."""
        ctx = _make_ctx()
        events = [
            {"year": 1689, "label": "1689", "note": "chuyến tuần thứ hai của Khang Hy", "level": 0},
            {"year": 1751, "label": "1751", "note": "Càn Long đi tuần lần đầu", "level": 1, "side": "r"},
            {"year": (1764, 1770), "label": "1764–1770", "note": "bộ tranh của Càn Long, Từ Dương chỉ đạo", "level": 2},
        ]
        dimensions = [{"start": 1689, "end": 1751, "label": "62 năm"}]
        ruler = RulerTimeline(
            (0.0, 4.0), 1680, 1780,
            fig="FIG. 4", title="Hai chuyến tuần, hai bộ tranh",
            footer="OBJECTS OF ASIA", events=events, dimensions=dimensions
        )
        canvas = PillowCanvas((1920, 1080), (242, 239, 233))
        ruler.draw(canvas, 2.0, ctx)
        golden = Image.open(GOLDEN_DIR / "timeline_two_sets.png")
        self.assertEqual(canvas.image.tobytes(), golden.tobytes())
