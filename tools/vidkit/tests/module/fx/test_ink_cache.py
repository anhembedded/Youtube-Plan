import unittest
from unittest import mock

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

from tests.fakes.doubles import make_ctx
from vidkit.assets.impl.file_font_source import FileFontSource
from vidkit.core import PaddedLanczosSampler, PillowCanvas, PillowTextRenderer
from vidkit.fx import SourceLineLayer, SubtitleLayer, TextLayer

SIZE = (270, 480)


class TestInkCache(unittest.TestCase):
    def test_font_source_loads_a_file_once_per_role_and_size(self):
        """VK-18, EPIC-014A: the same (role, size) gives the font already loaded, not a new read of the file."""
        source = FileFontSource("BeVietnamPro")
        with mock.patch("vidkit.assets.impl.file_font_source.ImageFont.truetype", wraps=ImageFont.truetype) as truetype:
            first, again = source.load(20, bold=True), source.load(20, bold=True)
            source.load(21, bold=True)
        self.assertIs(first, again)
        self.assertEqual(truetype.call_count, 2)

    def test_layers_draw_their_text_once_for_unchanged_frames(self):
        """VK-01, VK-05, EPIC-014A: a still caption is rendered once and every later frame composites the same layer."""
        ctx = make_ctx()
        layers = [TextLayer("Hello there", (0.0, 5.0)), SourceLineLayer("The Met", (0.0, 5.0)), SubtitleLayer([(0.0, 5.0, "Spoken words")], (0.0, 5.0))]
        with mock.patch.object(PillowTextRenderer, "render_lines", autospec=True, side_effect=PillowTextRenderer.render_lines) as render:
            for layer in layers:
                for t in (1.0, 1.5, 2.0):
                    layer.draw(PillowCanvas(SIZE, (10, 20, 30)), t, ctx)
        self.assertEqual(render.call_count, 3)   # one per layer (SourceLineLayer goes through render, which calls render_lines)

    def test_cached_frame_equals_an_uncached_one(self):
        """VK-01: the frame from a cached layer is the frame of a layer drawn fresh."""
        ctx = make_ctx()
        warm = TextLayer("Hello there", (0.0, 5.0))
        warm.draw(PillowCanvas(SIZE, (10, 20, 30)), 1.0, ctx)
        a, b = PillowCanvas(SIZE, (10, 20, 30)), PillowCanvas(SIZE, (10, 20, 30))
        warm.draw(a, 2.0, ctx)
        TextLayer("Hello there", (0.0, 5.0)).draw(b, 2.0, ctx)
        self.assertIsNone(ImageChops.difference(a.image, b.image).getbbox())

    def test_shadow_blur_on_the_box_equals_blur_on_the_frame(self):
        """VK-05, EPIC-014A: blurring only the box around the text gives the pixels of blurring the whole frame."""
        font = ImageFont.load_default(40)
        for blur in (1.0, 5.0, 13.0):
            shadow = Image.new("RGBA", (400, 300), (0, 0, 0, 0))
            ImageDraw.Draw(shadow).text((206, 153), "Box blur", font=font, fill=(0, 0, 0, 200), anchor="mm", stroke_width=2, stroke_fill=(0, 0, 0, 200))
            whole = shadow.filter(ImageFilter.GaussianBlur(blur))
            self.assertIsNone(ImageChops.difference(PillowTextRenderer._blurred(shadow, blur), whole).getbbox(), f"blur {blur}")

    def test_sampler_keeps_the_copies_of_two_pictures(self):
        """VK-01, VK-07, EPIC-014A: the default cache holds at least 16 copies."""
        self.assertGreaterEqual(PaddedLanczosSampler()._max, 16)

    def test_subtitle_highlight_word_is_cached_across_frames_of_same_word(self):
        """VK-01, VK-24, EPIC-014A: highlighted spoken word is rendered once per word index and equals an uncached draw."""
        ctx = make_ctx()
        sub = SubtitleLayer([(0.0, 6.0, "Hello world")], (0.0, 6.0), highlight=True)
        with mock.patch.object(PillowTextRenderer, "render_lines", autospec=True, side_effect=PillowTextRenderer.render_lines) as render:
            for t in (1.0, 1.1, 4.0, 4.1):
                sub.draw(PillowCanvas(SIZE, (10, 20, 30)), t, ctx)
        self.assertEqual(render.call_count, 3)   # 1 for the cue + 1 for word 0 + 1 for word 1
        for t in (1.1, 4.1):
            a, b = PillowCanvas(SIZE, (10, 20, 30)), PillowCanvas(SIZE, (10, 20, 30))
            sub.draw(a, t, ctx)
            SubtitleLayer([(0.0, 6.0, "Hello world")], (0.0, 6.0), highlight=True).draw(b, t, ctx)
            self.assertEqual(a.image.tobytes(), b.image.tobytes())

    def test_patch_composite_and_ink_bounds_preserve_exact_pixels_and_faint_alpha(self):
        """VK-01, VK-05, VK-08: an ink patch composites at its origin identically to the full-size layer at 0, partial and full opacity, and its bounds ignore alpha <= 32."""
        from vidkit.fx import InkLayer
        from vidkit.scene import Layer

        class Probe(InkLayer):
            kind, source, text, span = "text", "", "", (0.0, 1.0)

            def draw(self, canvas, t, ctx):
                pass

        ctx = type("C", (), {"theme": 1, "fonts": 2, "text": PillowTextRenderer()})()
        probe = Probe()
        raw = Image.new("RGBA", (40, 40), (0, 0, 0, 0))
        raw.putpixel((10, 10), (200, 100, 50, 200))
        ink = probe._ink("k", (40, 40), ctx, lambda: raw.copy())
        self.assertEqual((ink.image.size, ink.origin), ((1, 1), (10, 10)))
        for opacity in (0.0, 0.5, 1.0):
            a, ref = PillowCanvas((40, 40), (10, 20, 30)), PillowCanvas((40, 40), (10, 20, 30))
            probe._show(a, ink, opacity)
            ref.composite(raw.copy(), opacity)
            self.assertEqual(a.image.tobytes(), ref.image.tobytes())
        self.assertEqual(ink.bounds, PillowTextRenderer().ink_bounds(raw))
        self.assertIs(probe._ink("k", (40, 40), ctx, lambda: self.fail("drawn again")), ink)
        faint = probe._ink("faint", (40, 40), ctx, lambda: Image.new("RGBA", (40, 40), (255, 255, 255, 16)))
        self.assertIsNone(faint.bounds)
        probe.clear_cache()
        self.assertIsNot(probe._ink("k", (40, 40), ctx, lambda: raw.copy()), ink)
        self.assertIsInstance(probe, Layer)

    def test_composite_with_origin_places_a_small_layer_and_rejects_one_outside(self):
        """VK-05: `Canvas.composite(layer, opacity, origin)` puts a smaller layer at `origin` like a full-size one; a layer outside the canvas, a float origin or a small layer without origin raises."""
        small, full = Image.new("RGBA", (2, 2), (255, 0, 0, 255)), Image.new("RGBA", (10, 10), (0, 0, 0, 0))
        full.paste(small, (3, 4))
        a, b = PillowCanvas((10, 10), (9, 9, 9)), PillowCanvas((10, 10), (9, 9, 9))
        a.composite(small, 1.0, (3, 4))
        b.composite(full)
        self.assertEqual(a.image.tobytes(), b.image.tobytes())
        for bad in ((9, 9), (-1, 0), (1.5, 0)):
            with self.assertRaises(ValueError):
                PillowCanvas((10, 10)).composite(small, 1.0, bad)
        with self.assertRaises(ValueError):
            PillowCanvas((10, 10)).composite(small)
