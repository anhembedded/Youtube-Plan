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
