"""Module tests for FX-19 SourceTag and FX-20 Dateline (VK-70, CR-1, CR-2)."""
from __future__ import annotations

import unittest

from tests.fakes.doubles import make_ctx
from vidkit.core import PillowCanvas, Theme
from vidkit.fx import Dateline, LabelCardStyle, PanelCardStyle, SourceTag


class TestSourceTagModule(unittest.TestCase):
    def test_cr1_changing_source_colours_changes_drawn_pixels(self):
        """CR-1, VK-70: Changing theme source colors alters rendered pixels for each category."""
        categories = [
            ("testimony", "source_testimony", (36, 59, 85), (20, 100, 200)),
            ("record", "source_record", (140, 74, 47), (200, 50, 50)),
            ("photo", "source_photo", (70, 68, 62), (30, 30, 30)),
            ("today", "source_today", (84, 102, 86), (10, 150, 50)),
        ]
        for cat, key, col1, col2 in categories:
            theme1 = Theme(card_style="label", panel_opacity=1.0, **{key: col1})
            theme2 = Theme(card_style="label", panel_opacity=1.0, **{key: col2})
            ctx1, ctx2 = make_ctx(theme1), make_ctx(theme2)

            tag = SourceTag(cat, "NARA Record Group", (0.0, 3.0), country="HOA KỲ", style=LabelCardStyle())
            canvas1 = PillowCanvas((1080, 1920), (200, 200, 200))
            canvas2 = PillowCanvas((1080, 1920), (200, 200, 200))

            tag.draw(canvas1, 1.0, ctx1)
            tag.draw(canvas2, 1.0, ctx2)

            bytes1 = canvas1.image.tobytes()
            bytes2 = canvas2.image.tobytes()
            self.assertNotEqual(bytes1, bytes2, f"Pixels did not change when altering {key} for category {cat}")

    def test_cr2_minimum_font_sizes(self):
        """CR-2, VK-70: Source tag text is >= 40 px in vertical (1080x1920) and >= 28 px in horizontal (1920x1080)."""
        ctx = make_ctx(Theme(card_style="label"))
        tag = SourceTag("record", "Bản đồ tác chiến MACV · Tháng 8/1964", (0.0, 3.0), country="HOA KỲ", size=32, style=LabelCardStyle())

        # Vertical 1080x1920
        box_v, fonts_v, dims_v, lines_v = tag._layout((1080, 1920), ctx)
        badge_f_v, country_f_v, detail_f_v = fonts_v
        self.assertGreaterEqual(detail_f_v.size, 40, f"vertical detail font size {detail_f_v.size} < 40")
        self.assertGreaterEqual(badge_f_v.size, 32, f"vertical badge font size {badge_f_v.size} < 32")

        # Horizontal 1920x1080
        box_h, fonts_h, dims_h, lines_h = tag._layout((1920, 1080), ctx)
        badge_f_h, country_f_h, detail_f_h = fonts_h
        self.assertGreaterEqual(detail_f_h.size, 28, f"horizontal detail font size {detail_f_h.size} < 28")
        self.assertGreaterEqual(badge_f_h.size, 22, f"horizontal badge font size {badge_f_h.size} < 22")

    def test_source_tag_bounds_and_rendering(self):
        """VK-70: Bounds returns Rect inside span and canvas contains rendered content."""
        ctx = make_ctx(Theme(card_style="label", panel_opacity=1.0))
        tag = SourceTag("testimony", "Lời kể cựu binh", (1.0, 4.0), country="VIỆT NAM", style=LabelCardStyle())

        self.assertIsNone(tag.bounds(0.5, ctx, (1080, 1920)))
        bounds = tag.bounds(2.0, ctx, (1080, 1920))
        self.assertIsNotNone(bounds)
        self.assertGreater(bounds.width, 100)
        self.assertGreater(bounds.height, 50)

        canvas = PillowCanvas((1080, 1920), (200, 200, 200))
        tag.draw(canvas, 2.0, ctx)
        # Check that canvas pixel at center of bounds has been altered
        cx, cy = round(bounds.x0 + bounds.width / 2), round(bounds.y0 + bounds.height / 2)
        px = canvas.image.getpixel((cx, cy))
        self.assertNotEqual(px[:3], (200, 200, 200))

    def test_compact_source_tag_scales_proportionally_in_draft(self):
        """VK-70: Explicit compact SourceTag (<28 px) scales cleanly via draw/bounds and rejects invalid inputs."""
        from vidkit.core import VidkitError

        ctx = make_ctx(Theme(card_style="panel", reference_width=1920, panel_opacity=0.85))
        tag = SourceTag("photo", "Tuy Hòa 1962 · NARA 28773", (0.0, 3.0), badge="ILLUSTRATIVE FILM", size=19, style=PanelCardStyle())
        b_full = tag.bounds(1.0, ctx, (1920, 1080))
        b_draft = tag.bounds(1.0, ctx, (960, 540))
        self.assertIsNotNone(b_full)
        self.assertIsNotNone(b_draft)
        self.assertLess(b_draft.height, b_full.height * 0.6)
        self.assertLess(b_draft.width, b_full.width * 0.6)
        c_full, c_draft = PillowCanvas((1920, 1080), (40, 40, 40)), PillowCanvas((960, 540), (40, 40, 40))
        tag.draw(c_full, 1.0, ctx)
        tag.draw(c_draft, 1.0, ctx)
        self.assertNotEqual(c_full.image.getpixel((round(b_full.x0 + 10), round(b_full.y0 + 10)))[:3], (40, 40, 40))
        self.assertNotEqual(c_draft.image.getpixel((round(b_draft.x0 + 5), round(b_draft.y0 + 5)))[:3], (40, 40, 40))
        self.assertIsNone(tag.bounds(1.0, ctx, (0, 1080)))
        with self.assertRaises(VidkitError):
            SourceTag("photo", "Detail", (0.0, 2.0), size=0)
        with self.assertRaises(VidkitError):
            SourceTag("photo", "Detail", (0.0, 2.0), edge=-0.1)

    def test_bare_source_tag_draws_text_without_panel_or_fade(self):
        """D-184 / EPIC-032E: panel=False, badge='', edge=0.0 draws identical crisp text at t=0 and t=end with no panel box."""
        ctx = make_ctx(Theme(card_style="panel", reference_width=1920, panel_opacity=0.85))
        tag = SourceTag("photo", "Minh họa nghệ thuật · Thử nghiệm CED-01", (0.0, 12.0), badge="", x=0.04, y=0.06, edge=0.0, size=24, panel=False)
        c0 = PillowCanvas((1920, 1080), (40, 60, 80))
        c6 = PillowCanvas((1920, 1080), (40, 60, 80))
        c12 = PillowCanvas((1920, 1080), (40, 60, 80))
        tag.draw(c0, 0.0, ctx)
        tag.draw(c6, 6.0, ctx)
        tag.draw(c12, 12.0, ctx)
        self.assertEqual(c0.image.tobytes(), c6.image.tobytes())
        self.assertEqual(c6.image.tobytes(), c12.image.tobytes())
        # Verify text was drawn while pixels outside glyph strokes keep exact background color (no box fill)
        b = tag.bounds(0.0, ctx, (1920, 1080))
        self.assertIsNotNone(b)
        self.assertNotEqual(c0.image.tobytes(), PillowCanvas((1920, 1080), (40, 60, 80)).image.tobytes())
        self.assertEqual(c0.image.getpixel((round(b.x1) - 1, round(b.y0))), (40, 60, 80, 255)[:len(c0.image.getpixel((0, 0)))])

        from types import SimpleNamespace
        from PIL import Image
        from vidkit.core import Composition, Picture
        from vidkit.fx import ImageLayer
        from vidkit.project.impl.caption_factories import SourceTagFactory
        from vidkit.qa import AiDisclosureRule
        from vidkit.scene import LayeredScene
        scope = SimpleNamespace(name="SC-1", seconds=12.0, moment=lambda v: 12.0 if v == "end" else float(v))
        made = SourceTagFactory().make({"fx": "FX-19", "category": "photo", "text": "Minh họa nghệ thuật · CED-01", "badge": "", "edge": 0.0, "panel": False}, scope)
        self.assertEqual(made.text, "Minh họa nghệ thuật · CED-01")
        self.assertEqual(made.amount(0.0), 1.0)
        ai_pic = Picture(Image.new("RGBA", (1920, 1080)), (0, 0, 0), path="VA-01_ai-v002.png")
        s = LayeredScene("SC-1", Composition(1920, 1080, 24, 12.0), (ImageLayer(ai_pic, (0.0, 12.0), "AI"), made))
        self.assertEqual(AiDisclosureRule().check(s), [])


class TestDatelineModule(unittest.TestCase):
    def test_cr2_dateline_minimum_font_sizes(self):
        """CR-2, VK-70: Dateline text is >= 40 px in vertical (1080x1920) and >= 28 px in horizontal (1920x1080)."""
        ctx = make_ctx(Theme(card_style="label"))
        dl = Dateline("VỊNH BẮC BỘ · ĐÊM 2 THÁNG 8, 1964", (0.0, 3.0), size=36, style=LabelCardStyle())

        # Vertical 1080x1920
        box_v, font_v, text_v, stripe_v, pxh_v, pxv_v = dl._layout((1080, 1920), ctx)
        self.assertGreaterEqual(font_v.size, 40, f"vertical font size {font_v.size} < 40")

        # Horizontal 1920x1080
        box_h, font_h, text_h, stripe_h, pxh_h, pxv_h = dl._layout((1920, 1080), ctx)
        self.assertGreaterEqual(font_h.size, 28, f"horizontal font size {font_h.size} < 28")

    def test_dateline_tracking_expands_width(self):
        """VK-70: caps_tracking expands the rendered text width."""
        theme_tracked = Theme(caps_tracking=0.20)
        theme_untracked = Theme(caps_tracking=0.0)
        ctx_tracked = make_ctx(theme_tracked)
        ctx_untracked = make_ctx(theme_untracked)

        dl = Dateline("VỊNH BẮC BỘ · ĐÊM 2 THÁNG 8, 1964", (0.0, 3.0))
        box_t = dl._layout((1080, 1920), ctx_tracked)[0]
        box_u = dl._layout((1080, 1920), ctx_untracked)[0]

        width_tracked = box_t[2] - box_t[0]
        width_untracked = box_u[2] - box_u[0]
        self.assertGreater(width_tracked, width_untracked)

    def test_dateline_alignments_and_card_styles(self):
        """VK-70, PRB-9, EPIC-016G: Dateline supports center and left align, and injected LabelCardStyle vs PanelCardStyle."""
        ctx = make_ctx(Theme(panel_opacity=1.0))
        rendered = {}
        for name, style in (("label", LabelCardStyle()), ("panel", PanelCardStyle())):
            for align in ("center", "left"):
                dl = Dateline("HÀ NỘI · 1972", (0.0, 3.0), align=align, style=style)
                canvas = PillowCanvas((1080, 1920), (50, 50, 50))
                dl.draw(canvas, 1.5, ctx)
                rendered[(name, align)] = canvas.image.tobytes()
                bounds = dl.bounds(1.5, ctx, (1080, 1920))
                self.assertIsNotNone(bounds)
                if align == "center":
                    card_center = bounds.x0 + bounds.width / 2
                    self.assertAlmostEqual(card_center, 540, delta=20)
                else:
                    self.assertAlmostEqual(bounds.x0, ctx.theme.safe_left, delta=10)
        self.assertNotEqual(rendered[("label", "center")], rendered[("panel", "center")])
