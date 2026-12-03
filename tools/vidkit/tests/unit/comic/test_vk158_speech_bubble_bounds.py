import unittest

from PIL import Image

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
