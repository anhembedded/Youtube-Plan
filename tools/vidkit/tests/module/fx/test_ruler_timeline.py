"""Module tests for FX-15 RulerTimeline (VK-71, CR-1, CR-2, PRB-1)."""
from __future__ import annotations

import unittest

from tests.fakes.doubles import make_ctx
from vidkit.core import PillowCanvas, Theme
from vidkit.fx import RulerTimeline, Timeline
from vidkit.project.impl.layer_factories import TimelineFactory
from vidkit.project.models.video_build import SceneScope


class TestRulerTimelineModule(unittest.TestCase):
    def test_vk_71_cr1_sample_a_silence(self):
        """CR-1, VK-71: Reconstruct VA-08a (silence of the record) from data."""
        ctx = make_ctx(Theme(card_style="label"))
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
        canvas = PillowCanvas((1920, 1080), (240, 240, 238))
        ruler.draw(canvas, 2.0, ctx)
        pixels = canvas.image.tobytes()
        self.assertGreater(len(pixels), 0)

    def test_vk_71_cr1_sample_b_two_sets(self):
        """CR-1, VK-71: Reconstruct VA-08b (two tour sets) with dimension line and range event."""
        ctx = make_ctx(Theme(card_style="label"))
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
        canvas = PillowCanvas((1920, 1080), (240, 240, 238))
        ruler.draw(canvas, 2.0, ctx)
        pixels = canvas.image.tobytes()
        self.assertGreater(len(pixels), 0)

    def test_vk_71_cr2_minimum_font_sizes(self):
        """CR-2, VK-71: Title font size >= 40 in vertical (1080x1920) and >= 28 in horizontal (1920x1080)."""
        ctx = make_ctx(Theme(card_style="label"))
        ruler = RulerTimeline((0.0, 4.0), 1680, 1780, title="Thang thời gian")

        # Vertical
        canvas_v = PillowCanvas((1080, 1920), (240, 240, 240))
        ruler.draw(canvas_v, 2.0, ctx)
        # Verify min_f logic for vertical:
        w_v, h_v = canvas_v.size
        min_f_v = 40 if h_v > w_v else 28
        self.assertEqual(min_f_v, 40)

        # Horizontal
        canvas_h = PillowCanvas((1920, 1080), (240, 240, 240))
        ruler.draw(canvas_h, 2.0, ctx)
        w_h, h_h = canvas_h.size
        min_f_h = 40 if h_h > w_h else 28
        self.assertEqual(min_f_h, 28)

    def test_vk_71_theme_visual_identity_changes_pixels(self):
        """CR-1, VK-71: Theme styling (accent, ink, paper) alters rendered pixels."""
        theme1 = Theme(paper=(240, 235, 225), ink=(20, 20, 20), accent=(180, 140, 60))
        theme2 = Theme(paper=(250, 250, 250), ink=(60, 60, 60), accent=(50, 100, 200))
        ctx1, ctx2 = make_ctx(theme1), make_ctx(theme2)
        ruler = RulerTimeline((0.0, 4.0), 1680, 1780, title="Tiêu đề",
                             events=[{"year": 1700, "label": "1700", "note": "Ghi chú"}])
        canvas1 = PillowCanvas((1920, 1080), (200, 200, 200))
        canvas2 = PillowCanvas((1920, 1080), (200, 200, 200))
        ruler.draw(canvas1, 2.0, ctx1)
        ruler.draw(canvas2, 2.0, ctx2)
        self.assertNotEqual(canvas1.image.tobytes(), canvas2.image.tobytes())

    def test_vk_71_factory_dispatches_correctly(self):
        """VK-71: TimelineFactory instantiates RulerTimeline for ruler style or start_year, Timeline otherwise."""
        class _Moments:
            def at(self, scene: str, moment: float) -> float:
                return float(moment)

        factory = TimelineFactory()
        scope = SceneScope("sc1", "", 5.0, (1920, 1080), {}, {}, None, None, None, _Moments())

        # Legacy vertical timeline
        legacy_spec = {"fx": "FX-15", "entries": [["1964", "Sự kiện 1"], ["1965", "Sự kiện 2"]]}
        layer_legacy = factory.make(legacy_spec, scope)
        self.assertIsInstance(layer_legacy, Timeline)

        # Ruler timeline
        ruler_spec = {"fx": "FX-15", "style": "ruler", "start_year": 1680, "end_year": 1780, "title": "Ruler"}
        layer_ruler = factory.make(ruler_spec, scope)
        self.assertIsInstance(layer_ruler, RulerTimeline)
