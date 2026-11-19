"""Regression tests for three layout defects found on the first real trial frames of the museum-label look (EPIC-013G, owner, 2026-11-15): letter-spaced capitals,
the ruler timeline caption on top of its footer, and the map plate in a landscape frame (VK-29, VK-48, VK-69, VK-71, VK-72, D-111)."""
from __future__ import annotations

import math
import unittest

from PIL import Image, ImageChops, ImageDraw

from tests.fakes.doubles import FakeMapSource
from vidkit.assets import FileFontSource
from vidkit.core import Ctx, PillowCanvas, PillowTextRenderer, Theme
from vidkit.fx import MapPlate, RulerTimeline
from vidkit.fx.impl.drawing import draw_spaced
from vidkit.project import ConsoleReporter


def _ctx() -> Ctx:
    fonts = FileFontSource("BeVietnamPro", fonts={"serif": "SourceSerif4-Regular.ttf", "serif_semibold": "SourceSerif4-Semibold.ttf",
                                                  "serif_italic": "SourceSerif4-It.ttf", "sans": "BeVietnamPro-Regular.ttf", "sans_bold": "BeVietnamPro-Bold.ttf"})
    theme = Theme(background=(171, 171, 171), paper=(243, 240, 233), ink=(31, 31, 33), accent=(206, 175, 91), accent_deep=(150, 122, 52),
                  rule=(120, 120, 118), card_style="label", corner_radius=0, panel_opacity=1.0, pulse=False)
    return Ctx(theme, fonts, ConsoleReporter(), PillowTextRenderer())


def _ink_box(image: Image.Image, region: tuple[int, int, int, int]) -> tuple[int, int, int, int] | None:
    return image.crop(region).point(lambda v: 255 if v > 100 else 0).getbbox()


def _overlap(a: tuple, b: tuple) -> bool:
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


class TestLabelLayoutRegressions(unittest.TestCase):
    def test_regression_letter_spaced_capitals_share_one_baseline(self):
        """EPIC-013G trial frames, owner 2026-11-15: in "CÂU HỎI" and "FIG. 1" every letter was drawn from the top of its own ink, so capitals with a tall accent
        and the full stop sat lower or higher than their neighbours; now all glyphs of one line rest on one baseline (VK-69, VK-70, VK-71, VK-72)."""
        ctx = _ctx()
        font = ctx.fonts.load_role("sans_bold", 80)
        text, tracking = "HÂỎ.", 0.12
        image = Image.new("L", (700, 260), 0)
        draw_spaced(ImageDraw.Draw(image), (20, 40), text, font, (255,), tracking)
        space = round(font.size * tracking)
        x, bottoms = 20.0, []
        for ch in text:
            width = font.getlength(ch)
            box = _ink_box(image, (round(x) - 1, 0, round(x + width) + 1, 260))
            self.assertIsNotNone(box, ch)
            bottoms.append((ch, box[3]))
            x += width + space
        baseline = bottoms[0][1]
        for ch, bottom in bottoms:
            self.assertLessEqual(abs(bottom - baseline), 2, f"{ch} rests {bottom - baseline} px off the baseline of H")

    def test_regression_ruler_caption_of_a_silence_never_sits_on_the_footer(self):
        """EPIC-013G trial frame G4, owner 2026-11-15: on a 1920 x 1080 frame the italic caption under a silence interval was drawn over the footer text at the
        bottom right of the plate; now the footer moves aside (VK-71)."""
        ctx = _ctx()
        silences = [{"start": 1698, "end": 1979, "label": "1698 đến 1979: hồ sơ không nói ai đã giữ cuộn tranh"}]
        events = [{"year": 1698, "label": "KHOẢNG 1698", "note": "niên đại cuộn ba (Vương Huy)", "level": 0}, {"year": 1979, "label": "1979", "note": "Met mua cuộn ba", "level": 0, "side": "r"}]

        def draw(footer: str, sil: list) -> Image.Image:
            canvas = PillowCanvas((1920, 1080), (242, 239, 233))
            RulerTimeline((0.0, 4.0), 1680, 1780, fig="FIG. 3", title="Hồ sơ không nói ai đã giữ cuộn tranh", footer=footer, events=events, silences=sil,
                          scale_break={"after": 1780, "resume": 1970}).draw(canvas, 2.0, ctx)
            return canvas.image.convert("L")

        def changed(a: Image.Image, b: Image.Image) -> tuple[int, int, int, int]:
            return ImageChops.difference(a, b).point(lambda v: 255 if v > 8 else 0).getbbox()

        with_footer, no_footer = draw("OBJECTS OF ASIA", silences), draw("", silences)
        footer_box = changed(with_footer, no_footer)
        silence_box = changed(no_footer, draw("", [{**silences[0], "label": ""}]))
        self.assertIsNotNone(footer_box)
        self.assertIsNotNone(silence_box)
        self.assertFalse(_overlap(footer_box, silence_box), f"footer {footer_box} sits on the silence {silence_box}")

    def test_regression_map_plate_in_a_landscape_frame_keeps_text_and_land_inside(self):
        """EPIC-013G trial frame G5, owner 2026-11-15: in a 1920 x 1080 frame the title was cut at the plate edge, the coast was drawn past the neatline, the window
        was stretched to the box so the map looked squashed, and the labels of three close cities lay on one another (VK-72)."""
        ctx = _ctx()
        land = FakeMapSource({"ne_50m_land.geojson": [{"type": "Feature", "geometry": {"type": "Polygon", "coordinates": [[[100.0, 20.0], [130.0, 20.0], [130.0, 45.0], [100.0, 45.0], [100.0, 20.0]]]}, "properties": {}}]})
        places = [{"name": "Dương Châu", "lon": 119.4, "lat": 32.4, "side": "l"}, {"name": "Nam Kinh", "lon": 118.8, "lat": 32.05, "side": "r"},
                  {"name": "Tô Châu", "lon": 120.6, "lat": 31.3, "side": "l"}]
        plate = MapPlate((0.0, 4.0), (112.0, 122.0, 29.0, 41.5), map_source=land, places=places, title="Tuyến tuần phương Nam năm một nghìn sáu trăm tám mươi chín",
                         subtitle="BẮC KINH → HÀNG CHÂU", footer="OBJECTS OF ASIA")
        canvas = PillowCanvas((1920, 1080), (171, 171, 171))
        plate.draw(canvas, 2.0, ctx)
        image = canvas.image.convert("RGB")
        w, h = canvas.size
        outside = [(x, y) for x in range(round(w * 0.95) + 3, w, 7) for y in range(0, h, 9)]
        self.assertEqual({image.getpixel(p) for p in outside}, {(171, 171, 171)}, "ink past the right edge of the plate: the title is cut")
        x0, y0, x1, y1 = plate.fitted_box((w, h))
        self.assertEqual(image.getpixel((round(x1) + 12, round(y0 + (y1 - y0) * 0.75))), image.getpixel((round(x1) + 12, round(y1 - 4))), "land drawn past the neatline")
        lon_span, lat_span = 10.0 * math.cos(math.radians(35.25)), 12.5
        self.assertAlmostEqual((x1 - x0) / (y1 - y0), lon_span / lat_span, delta=0.02)
        rects = plate.label_rects((w, h), ctx)
        for i, a in enumerate(rects):
            for b in rects[i + 1:]:
                self.assertFalse(_overlap(a, b), f"labels {a} and {b} lie on one another")


class TestSecondTrialRegressions(unittest.TestCase):
    def test_regression_the_plate_map_gets_its_land_from_the_map_source_of_the_build(self):
        """EPIC-013G review, owner 2026-11-15: `JourneyFactory` built `MapPlate` without a `map_source`, so a real scene had no land and no borders; the factory now
        carries the source the composition root gives it (VK-72)."""
        from tests.fakes.doubles import FakeMapSource as Fake
        from vidkit.project.impl.layer_factories import JourneyFactory
        from vidkit.project.models.video_build import SceneScope
        spec = {"fx": "FX-08", "style": "plate", "window": [110.0, 120.0, 30.0, 38.0], "span": [0, 3]}
        class _Moment:
            def at(self, scene, moment):
                return float(moment)
        scope = SceneScope("SC-1", "", 3.0, (1080, 1920), {}, {}, None, None, None, _Moment())
        ctx = _ctx()
        pictures = []
        for source in (None, Fake()):
            canvas = PillowCanvas((1080, 1920), (171, 171, 171))
            JourneyFactory(source).make(spec, scope).draw(canvas, 1.5, ctx)
            pictures.append(canvas.image.tobytes())
        self.assertNotEqual(pictures[0], pictures[1], "a source changes nothing: the plate still draws no land")

    def test_regression_a_long_dateline_stays_inside_a_vertical_frame(self):
        """EPIC-013G review, owner 2026-11-15: a long dateline ran past the right edge of a 1080 x 1920 frame; it now shrinks and shifts to stay inside (VK-70)."""
        from vidkit.fx import Dateline, LabelCardStyle
        ctx = _ctx()
        canvas = PillowCanvas((1080, 1920), (171, 171, 171))
        d = Dateline("VỊNH BẮC BỘ · ĐÊM 2 THÁNG 8, 1964 · HAI NGÀY SAU", (0.0, 3.0), style=LabelCardStyle())
        d.draw(canvas, 1.5, ctx)
        rect = d.bounds(1.5, ctx, (1080, 1920))
        self.assertGreaterEqual(rect.x0, 0)
        self.assertLessEqual(rect.x1, 1080)

    def test_regression_the_last_note_of_a_ruler_timeline_stays_inside_the_plate(self):
        """EPIC-013G review, owner 2026-11-15: the note of an event near the right end of the ruler was cut by the edge of the frame; it is now moved back inside
        the ruler's width (VK-71)."""
        ctx = _ctx()
        for size in ((1920, 1080), (1080, 1920)):
            canvas = PillowCanvas(size, (242, 239, 233))
            events = [{"year": 1979, "label": "1979", "note": "Met mua cuộn ba về bảo tàng ở New York", "level": 0}]
            RulerTimeline((0.0, 4.0), 1680, 1990, title="T", events=events).draw(canvas, 2.0, ctx)
            ink = _ink_box(canvas.image.convert("L").point(lambda v: 255 - v), (round(size[0] * 0.95), 0, size[0], size[1]))
            self.assertIsNone(ink, f"note ink past the ruler's right end on {size}")
