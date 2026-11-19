"""EPIC-016H tests: crop-region blur pixel equivalence, static-content caching, cache bounds, and clear_cache."""
from __future__ import annotations

import unittest

from PIL import Image, ImageDraw, ImageFilter

from tests.fakes.doubles import FakeCamera, flat_footage, make_ctx, make_picture
from vidkit.core import PaddedLanczosSampler, PillowCanvas
from vidkit.fx import (
    CardLine,
    FootageLayer,
    InfoCard,
    LabelCardPainter,
    MapJourney,
    MiniMap,
    PanelCardPainter,
    QuestionCard,
    Spotlight,
    SubtitleLayer,
)
from vidkit.fx.impl.drawing import panel


def _full_frame_panel(size, box, fill, outline, opacity, radius, line, glow=0.0):
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    if glow > 0:
        halo = Image.new("RGBA", size, (0, 0, 0, 0))
        ImageDraw.Draw(halo).rounded_rectangle(box, radius=radius, outline=outline + (round(150 * opacity),), width=max(1, round(line * 2)))
        layer.alpha_composite(halo.filter(ImageFilter.GaussianBlur(glow)))
    draw = ImageDraw.Draw(layer)
    draw.rounded_rectangle(box, radius=radius, fill=fill + (round(215 * opacity),), outline=outline + (round(255 * opacity),), width=max(1, round(line)))
    return layer


def _full_frame_map_journey(mj: MapJourney, size, t: float, ctx) -> Image.Image:
    w, h = size
    k = w / ctx.theme.reference_width
    a = mj.amount(t)
    route, stops = mj._route(t)
    to_frame = mj._camera.transform_at(t)
    glow, line = Image.new("RGBA", (w, h), (0, 0, 0, 0)), Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(glow).line(route, fill=ctx.theme.accent + (round(230 * a),), width=max(4, round(16 * k)), joint="curve")
    c = PillowCanvas(size, (10, 20, 30))
    c.composite(glow.filter(ImageFilter.GaussianBlur(8 * k)))
    draw = ImageDraw.Draw(line)
    draw.line(route, fill=(255, 255, 255, round(255 * a)), width=max(2, round(5 * k)), joint="curve")
    for i, p in enumerate(mj._points[:stops]):
        x, y = to_frame.apply_point(*p)
        r = max(4, round((12 + (6 if i == stops - 1 else 0)) * k))
        draw.ellipse((x - r, y - r, x + r, y + r), fill=ctx.theme.accent + (round(255 * a),), outline=(255, 255, 255, round(255 * a)), width=max(1, round(3 * k)))
    c.composite(line)
    return c.image


class TestEpic016hCaching(unittest.TestCase):
    def test_cropped_panel_blur_matches_full_frame_pixel_for_pixel(self):
        size = (360, 640)
        for box in [(60.0, 120.0, 300.0, 240.0), (2.0, 4.0, 180.0, 90.0), (180.0, 500.0, 358.0, 638.0)]:
            for opacity in (0.45, 1.0):
                for glow in (0.0, 10.0):
                    with self.subTest(box=box, opacity=opacity, glow=glow):
                        c_ref = PillowCanvas(size, (15, 25, 35))
                        c_opt = PillowCanvas(size, (15, 25, 35))
                        c_ref.composite(_full_frame_panel(size, box, (20, 20, 20), (212, 175, 55), opacity, 18.0, 3.0, glow))
                        c_opt.composite(panel(size, box, (20, 20, 20), (212, 175, 55), opacity, 18.0, 3.0, glow))
                        self.assertEqual(c_ref.image.tobytes(), c_opt.image.tobytes())

    def test_card_painters_cache_static_frames_and_match_uncached_with_rule_and_pulse(self):
        ctx = make_ctx()
        lines = [CardLine("1,200 BCE", "title"), "---", "Bronze Age"]
        for painter_cls in (PanelCardPainter, LabelCardPainter):
            with self.subTest(painter_cls.__name__):
                cached_painter = painter_cls()
                card = InfoCard(lines, (0.0, 4.0), painter=cached_painter)
                c1, c2 = PillowCanvas((270, 480), (10, 20, 30)), PillowCanvas((270, 480), (10, 20, 30))
                card.draw(c1, 1.5, ctx)
                self.assertEqual(len(cached_painter._cache), 1)
                card.draw(c2, 2.0, ctx)
                self.assertEqual(c1.image.tobytes(), c2.image.tobytes())
                fresh = InfoCard(lines, (0.0, 4.0), painter=painter_cls())
                c_fresh = PillowCanvas((270, 480), (10, 20, 30))
                fresh.draw(c_fresh, 1.5, ctx)
                self.assertEqual(c2.image.tobytes(), c_fresh.image.tobytes())
                card.clear_cache()
                self.assertEqual(len(cached_painter._cache), 0)

        p_cached = PanelCardPainter()
        q_cached = QuestionCard(["Why?"], (0.0, 4.0), painter=p_cached)
        q_fresh = QuestionCard(["Why?"], (0.0, 4.0), painter=PanelCardPainter())
        c_qc, c_qf = PillowCanvas((270, 480), (10, 20, 30)), PillowCanvas((270, 480), (10, 20, 30))
        q_cached.draw(c_qc, 1.0, ctx)
        q_cached.draw(c_qc, 1.6, ctx)
        q_fresh.draw(c_qf, 1.0, ctx)
        q_fresh.draw(c_qf, 1.6, ctx)
        self.assertEqual(c_qc.image.tobytes(), c_qf.image.tobytes())

    def test_question_card_static_spans_depend_on_painter_pulse_support(self):
        self.assertEqual(QuestionCard(["Why?"], (0.0, 4.0), painter=PanelCardPainter()).static_spans, ())
        self.assertEqual(len(QuestionCard(["Why?"], (0.0, 4.0), painter=LabelCardPainter()).static_spans), 1)

    def test_spotlight_caches_mask_and_shade_with_bounds(self):
        ctx = make_ctx()
        spot = Spotlight(FakeCamera(), (100, 100, 250, 250), (0.0, 4.0))
        c1, c2 = PillowCanvas((270, 480), (10, 20, 30)), PillowCanvas((270, 480), (10, 20, 30))
        spot.draw(c1, 1.5, ctx)
        spot.draw(c2, 2.0, ctx)
        self.assertEqual(c1.image.tobytes(), c2.image.tobytes())
        self.assertLessEqual(len(spot._mask_cache), 4)
        self.assertLessEqual(len(spot._shade_cache), 2)
        spot.clear_cache()
        self.assertEqual(len(spot._mask_cache), 0)
        self.assertEqual(len(spot._shade_cache), 0)

    def test_map_journey_cropped_glow_matches_full_frame_byte_for_byte(self):
        ctx = make_ctx()
        mj = MapJourney(FakeCamera(), [(50, 50), (200, 300)], (0.0, 3.0))
        c_opt = PillowCanvas((270, 480), (10, 20, 30))
        mj.draw(c_opt, 1.5, ctx)
        ref_img = _full_frame_map_journey(mj, (270, 480), 1.5, ctx)
        self.assertEqual(c_opt.image.tobytes(), ref_img.tobytes())

    def test_mini_map_view_static_spans_and_pixel_identity(self):
        ctx = make_ctx()
        mm = MiniMap(None, make_picture(800, 60), (0.0, 4.0), view=(100, 300), labels=("A", "B"))
        self.assertEqual(len(mm.static_spans), 1)
        s = mm.static_spans[0]
        c1, c2 = PillowCanvas((270, 480), (10, 20, 30)), PillowCanvas((270, 480), (10, 20, 30))
        mm.draw(c1, s.start + 0.25 * s.duration, ctx)
        mm.draw(c2, s.start + 0.75 * s.duration, ctx)
        self.assertEqual(c1.image.tobytes(), c2.image.tobytes())

    def test_footage_layer_vignette_cache_and_clear(self):
        ctx = make_ctx()
        fl = FootageLayer(flat_footage([(100, 90, 80)] * 10), PaddedLanczosSampler(), "NARA", (0.0, 2.0), vignette=0.4)
        c1, c2 = PillowCanvas((270, 480), (0, 0, 0)), PillowCanvas((270, 480), (0, 0, 0))
        fl.draw(c1, 0.5, ctx)
        self.assertEqual(len(fl._vignette_cache), 1)
        fl.draw(c2, 0.5, ctx)
        self.assertEqual(c1.image.tobytes(), c2.image.tobytes())
        fl.clear_cache()
        self.assertEqual(len(fl._vignette_cache), 0)

    def test_subtitle_layer_static_spans_highlight_and_clear_cache(self):
        ctx = make_ctx()
        sub_static = SubtitleLayer([(0.0, 2.0, "Hello world")], (0.0, 2.0), highlight=False)
        sub_overlap = SubtitleLayer([(0.0, 2.0, "First"), (1.0, 3.0, "Second")], (0.0, 3.0), highlight=False)
        sub_hi = SubtitleLayer([(0.0, 2.0, "Hello world")], (0.0, 2.0), highlight=True)
        self.assertEqual(len(sub_static.static_spans), 1)
        self.assertEqual(sub_overlap.static_spans, ())
        self.assertEqual(sub_hi.static_spans, ())
        for i in range(6):
            c = PillowCanvas((270, 480), (0, 0, 0))
            sub_hi.draw(c, 0.01 * (i + 1), ctx)
        self.assertGreaterEqual(len(sub_hi._cache), 6)
        self.assertLessEqual(len(sub_hi._word_cache), 2)
        sub_hi.clear_cache()
        self.assertEqual(len(sub_hi._cache), 0)
        self.assertEqual(len(sub_hi._word_cache), 0)
