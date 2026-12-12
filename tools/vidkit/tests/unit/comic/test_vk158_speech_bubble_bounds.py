import unittest

from PIL import Image, ImageDraw

from vidkit.comic import (
    ComicSfxTextLayer,
    ExtractedBubbleOverlayLayer,
    SfxTextSpec,
    SpeechBubbleSpec,
    VectorSpeechBubbleLayer,
)
from vidkit.core import Picture, PillowCanvas, Span
from tests.fakes.doubles import make_ctx


class TestVk158SpeechBubbleBounds(unittest.TestCase):
    def test_vk158_paper_fits_ink_inside_the_contour_through_pop(self):
        from pathlib import Path

        image = Image.new("RGBA", (120, 100))
        ImageDraw.Draw(image).ellipse((8, 4, 111, 88), fill=(255, 245, 222, 255), outline=(24, 18, 20, 255), width=3)
        picture = Picture(image, (0, 0, 0))
        box = (0.1, 0.1, 0.9, 0.9)
        plain = SpeechBubbleSpec("extracted_overlay", "", box, overlay_image_path=Path("paper.png"))
        text = SpeechBubbleSpec(
            "extracted_overlay", "Quite a long first row\nAnother long row", box,
            overlay_image_path=Path("paper.png"), text_box_ratio=(0.02, 0.02, 0.98, 0.98),
        )
        renderers = [ExtractedBubbleOverlayLayer(picture, spec, Span(0, 1)) for spec in (plain, text)]
        for time in (0, 0.07, 0.35):
            canvases = [PillowCanvas((340, 220), (10, 20, 30)) for _ in renderers]
            for canvas, layer in zip(canvases, renderers):
                layer.draw(canvas, time, make_ctx())
            blank, lettered = (c.image for c in canvases)
            changed = [(x, y) for y in range(blank.height) for x in range(blank.width)
                       if blank.getpixel((x, y)) != lettered.getpixel((x, y))]
            self.assertGreater(len(changed), 100)
            self.assertTrue(all(blank.getpixel((x + dx, y + dy))[0] > 200 for x, y in changed
                                for dx, dy in ((0, 0), (-6, 0), (6, 0), (0, -6), (0, 6))))

    def test_vk158_paper_bubble_highlights_only_the_spoken_phrase(self):
        from pathlib import Path

        paper = Picture(Image.new("RGBA", (200, 100), (255, 245, 222, 255)), (0, 0, 0))
        spec = SpeechBubbleSpec(
            "extracted_overlay", "It was pretty\nchill.", (0.1, 0.1, 0.9, 0.9),
            target_phrase="pretty chill", overlay_image_path=Path("paper.png"),
            pop_seconds=0, text_box_ratio=(0.1, 0.1, 0.9, 0.8),
        )
        layer = ExtractedBubbleOverlayLayer(paper, spec, Span(0, 3), Span(1, 2))

        def colours(t):
            canvas = PillowCanvas((400, 200), (10, 20, 30))
            layer.draw(canvas, t, make_ctx())
            return {colour for _, colour in canvas.image.getcolors(canvas.image.width * canvas.image.height)}

        self.assertIn((28, 22, 28, 255), colours(0.5))
        self.assertNotIn((150, 56, 84, 255), colours(0.5))
        self.assertIn((150, 56, 84, 255), colours(1.5))
        self.assertIn((28, 22, 28, 255), colours(1.5))
        self.assertNotIn((150, 56, 84, 255), colours(2.5))

    def test_vk158_vector_speech_bubble_bounds_and_text(self):
        """VK-158: VectorSpeechBubbleLayer renders styles, exposes Layer.text and returns exact Rect bounds."""
        for style in ("normal", "spiky_shout", "dashed_whisper", "cloud_thought", "hesitation", "deadpan_minimal"):
            spec = SpeechBubbleSpec(
                style=style,
                text="I didn't mean to!",
                box_ratio=(0.1, 0.2, 0.5, 0.4),
                tail_tip_ratio=(0.6, 0.45),
                target_phrase="I didn't mean to!",
            )
            layer = VectorSpeechBubbleLayer(spec, Span(0.0, 2.0), target_phrase_span=Span(0.2, 1.8))
            self.assertEqual(layer.text, "I didn't mean to!")
            self.assertEqual(layer.comic_tag().role, "comic_speech")
            self.assertEqual(layer.comic_tag().target_phrase_span, Span(0.2, 1.8))
            rect = layer.bounds(0.5, make_ctx(), (200, 100))
            self.assertIsNotNone(rect)
            self.assertAlmostEqual(rect.x0, 20.0, delta=2.0)
            self.assertAlmostEqual(rect.x1, 100.0, delta=2.0)
            canvas = PillowCanvas((200, 100), (10, 20, 30))
            layer.draw(canvas, 0.5, make_ctx())
            self.assertEqual(canvas.image.getpixel((60, 30))[3], 255)

    def test_vk158_extracted_bubble_and_sfx_text(self):
        """VK-158: ExtractedBubbleOverlayLayer and ComicSfxTextLayer pop in cleanly and report comic_tag."""
        from pathlib import Path
        bubble_img = Picture(Image.new("RGBA", (60, 40), (255, 250, 240, 255)), (0, 0, 0))
        spec = SpeechBubbleSpec(
            style="extracted_overlay",
            text="I didn't mean to!",
            box_ratio=(0.6, 0.15, 0.9, 0.55),
            overlay_image_path=Path("bubble.png"),
            pop_seconds=0.15,
        )
        overlay = ExtractedBubbleOverlayLayer(bubble_img, spec, Span(0.0, 2.0))
        self.assertEqual(overlay.text, "I didn't mean to!")
        c1 = PillowCanvas((200, 100), (0, 0, 0))
        overlay.draw(c1, 0.5, make_ctx())
        self.assertGreater(c1.image.getpixel((150, 35))[0], 200)

        sfx = ComicSfxTextLayer(SfxTextSpec(text="SPLASH!", anchor_ratio=(0.5, 0.3)), Span(0.0, 1.0))
        self.assertEqual(sfx.text, "SPLASH!")
        self.assertTrue(sfx.comic_tag().disruptive)
        self.assertIsNotNone(sfx.bounds(0.5, make_ctx(), (200, 100)))

    def test_regression_extracted_bubble_pop_scales_rendered_text_without_refit(self):
        """Regression (2026-12-12 AMN-15 cafe replay): fit lettering once at full size then scale with pop."""
        from pathlib import Path

        image = Image.new("RGBA", (240, 120))
        ImageDraw.Draw(image).ellipse((10, 8, 229, 106), fill=(255, 245, 222, 255), outline=(24, 18, 20, 255), width=4)
        spec = SpeechBubbleSpec(
            "extracted_overlay", "I ended up\neating noodles", (0.2, 0.1, 0.8, 0.6),
            overlay_image_path=Path("paper.png"), pop_seconds=0.20, text_box_ratio=(0.1, 0.14, 0.9, 0.78),
        )
        ctx = make_ctx()
        layer = ExtractedBubbleOverlayLayer(Picture(image, (0, 0, 0)), spec, Span(0.0, 1.0))
        c_pop = PillowCanvas((600, 300), (10, 20, 30))
        c_full = PillowCanvas((600, 300), (10, 20, 30))
        layer.draw(c_pop, 0.0, ctx)
        layer.draw(c_full, 0.5, ctx)
        self.assertEqual(layer._fit_size_at(0.0, (600, 300), ctx), layer._fit_size_at(0.5, (600, 300), ctx))
        self.assertNotEqual(c_pop.image.tobytes(), c_full.image.tobytes())

    def test_regression_extracted_bubble_hold_highlight_keeps_colour_to_end(self):
        """Regression (2026-12-12 AMN-15 cafe replay): hold_highlight=True prevents black snap-back before exit."""
        from pathlib import Path

        paper = Picture(Image.new("RGBA", (240, 120), (255, 245, 222, 255)), (0, 0, 0))
        spec = SpeechBubbleSpec(
            "extracted_overlay", "It was pretty\nchill.", (0.1, 0.1, 0.9, 0.9),
            target_phrase="pretty chill", overlay_image_path=Path("paper.png"),
            pop_seconds=0.0, text_box_ratio=(0.1, 0.1, 0.9, 0.8), hold_highlight=True,
        )
        layer = ExtractedBubbleOverlayLayer(paper, spec, Span(0.0, 3.0), Span(1.0, 2.0))
        c_late = PillowCanvas((400, 200), (10, 20, 30))
        layer.draw(c_late, 2.5, make_ctx())
        colours = {c for _, c in c_late.image.getcolors(c_late.image.width * c_late.image.height)}
        self.assertIn((150, 56, 84, 255), colours)

    def test_regression_extracted_bubble_clean_margin_and_max_font_ratio(self):
        """Regression (2026-12-12 AMN-15 cafe replay): max_font_ratio caps oversized lines and narrow boxes return None safely."""
        from pathlib import Path

        img = Image.new("RGBA", (240, 130))
        ImageDraw.Draw(img).ellipse((8, 6, 231, 118), fill=(255, 245, 222, 255), outline=(24, 18, 20, 255), width=4)
        pic = Picture(img, (0, 0, 0))
        ctx = make_ctx()
        cap = round(0.038 * 1080)
        uncapped = ExtractedBubbleOverlayLayer(
            pic, SpeechBubbleSpec("extracted_overlay", "I ended up\neating noodles", (0.385, 0.048, 0.628, 0.271),
                                  overlay_image_path=Path("paper.png"), text_box_ratio=(0.1, 0.15, 0.9, 0.76)),
            Span(0.0, 1.0),
        )
        capped = ExtractedBubbleOverlayLayer(
            pic, SpeechBubbleSpec("extracted_overlay", "I ended up\neating noodles", (0.385, 0.048, 0.628, 0.271),
                                  overlay_image_path=Path("paper.png"), text_box_ratio=(0.1, 0.15, 0.9, 0.76), max_font_ratio=0.038),
            Span(0.0, 1.0),
        )
        self.assertGreater(uncapped._fit_size_at(0.5, (1920, 1080), ctx), cap)
        self.assertEqual(capped._fit_size_at(0.5, (1920, 1080), ctx), cap)

        tiny = ExtractedBubbleOverlayLayer(
            pic, SpeechBubbleSpec("extracted_overlay", "Impossible", (0.1, 0.1, 0.11, 0.11),
                                  overlay_image_path=Path("paper.png"), text_box_ratio=(0.49, 0.49, 0.50, 0.50)),
            Span(0.0, 1.0),
        )
        self.assertIsNone(tiny._fit_size_at(0.5, (200, 100), ctx))
        tiny.draw(PillowCanvas((200, 100), (10, 20, 30)), 0.5, ctx)

    def test_regression_extracted_bubble_pickles_for_parallel_workers(self):
        """Regression (2026-12-12 VP-034 video-build): layer with target_phrase must pickle cleanly without re.Match."""
        import pickle
        from pathlib import Path

        paper = Picture(Image.new("RGBA", (120, 80), (255, 245, 222, 255)), (0, 0, 0))
        spec = SpeechBubbleSpec(
            "extracted_overlay", "It was\npretty chill.", (0.1, 0.1, 0.9, 0.9),
            target_phrase="pretty chill", overlay_image_path=Path("paper.png"),
        )
        layer = ExtractedBubbleOverlayLayer(paper, spec, Span(0.0, 2.0), Span(0.5, 1.5))
        restored = pickle.loads(pickle.dumps(layer))
        self.assertEqual(restored._phrase_span, layer._phrase_span)
