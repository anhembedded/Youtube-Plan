"""Regression tests for FX-08 MapPlate golden frames (VK-29, VK-72, D-022, D-108, CR-1)."""
from __future__ import annotations

from pathlib import Path
import unittest

from PIL import Image

from tests.fakes.doubles import FakeMapSource
from vidkit.assets import FileFontSource
from vidkit.core import Ctx, PillowCanvas, PillowTextRenderer, Theme
from vidkit.fx import MapPlate
from vidkit.project import ConsoleReporter

GOLDEN_DIR = Path(__file__).parent / "golden" / "map_plate"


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
            "sans": "BeVietnamPro-Regular.ttf",
            "sans_bold": "BeVietnamPro-Bold.ttf",
        },
    )
    return Ctx(theme, fonts, ConsoleReporter(), PillowTextRenderer())


class TestMapPlateGoldenFrames(unittest.TestCase):
    def test_vk_72_map_plate_amn8_matches_golden_exactly(self):
        """VK-29, VK-72, CR-1: Map plate sample AMN-8 (border_policy=none) matches golden bytes exactly."""
        ctx = _make_ctx()
        plate = MapPlate(
            span=(0.0, 4.0),
            window=(103.0, 128.4, 27.3, 42.0),
            map_source=FakeMapSource(),
            places=[
                {"name": "Bắc Kinh", "lon": 116.4, "lat": 39.9, "side": "l"},
                {"name": "Giang Ninh", "lon": 118.8, "lat": 32.0, "side": "r"},
            ],
            route=[(116.4, 39.9), (117.2, 36.6), (118.8, 32.0)],
            border_policy="none",
            fig="FIG. 1",
            title="Tuyến tuần thú năm 1689",
            subtitle="BẮC KINH → TỬ CẤM THÀNH",
            footer="OBJECTS OF ASIA",
        )
        canvas = PillowCanvas((1080, 1920), (242, 239, 233))
        plate.draw(canvas, 2.0, ctx)
        golden_file = GOLDEN_DIR / "map_plate_amn8.png"
        golden = Image.open(golden_file)
        self.assertEqual(canvas.image.tobytes(), golden.tobytes())

    def test_vk_72_map_plate_amn13_matches_golden_exactly(self):
        """VK-29, VK-72, CR-1: Map plate sample AMN-13 (border_policy=dashed) matches golden bytes exactly."""
        ctx = _make_ctx()
        plate = MapPlate(
            span=(0.0, 4.0),
            window=(105.0, 110.0, 17.5, 21.5),
            map_source=FakeMapSource(),
            places=[
                {"name": "Đồng Dương", "lon": 108.2, "lat": 18.8, "side": "r"},
                {"name": "Mỹ Sơn", "lon": 108.1, "lat": 18.0, "side": "l"},
            ],
            border_policy="dashed",
            fig="FIG. 2",
            title="Vương quốc Champa",
            subtitle="VỊ TRÍ ĐỊA LÝ",
            footer="LOST KINGDOMS",
        )
        canvas = PillowCanvas((1080, 1920), (242, 239, 233))
        plate.draw(canvas, 2.0, ctx)
        golden_file = GOLDEN_DIR / "map_plate_amn13.png"
        golden = Image.open(golden_file)
        self.assertEqual(canvas.image.tobytes(), golden.tobytes())
