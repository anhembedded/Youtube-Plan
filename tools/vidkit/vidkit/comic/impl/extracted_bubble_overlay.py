"""Extracted MasterFrame speech bubble pop-in overlay for `vidkit.comic` (VK-158)."""
from __future__ import annotations

from PIL import Image

from vidkit.core import Canvas, Ctx, Picture, Rect, SmoothStep, Span
from vidkit.scene import LayerKind

from ..contracts import ComicSpeechRenderer
from ..models import ComicMotionTag, SpeechBubbleSpec

__all__ = ["ExtractedBubbleOverlayLayer"]


class ExtractedBubbleOverlayLayer(ComicSpeechRenderer):
    """Pops in a pre-extracted RGBA speech bubble cutout from a MasterFrame synchronously with dialogue.

    >>> from pathlib import Path
    >>> from PIL import Image
    >>> from vidkit.core import Picture, Span
    >>> p = Picture(Image.new("RGBA", (20, 10), (255, 255, 255, 255)), (0, 0, 0))
    >>> sp = SpeechBubbleSpec("extracted_overlay", "Hi!", (0.5, 0.2, 0.8, 0.4), overlay_image_path=Path("b.png"))
    >>> ExtractedBubbleOverlayLayer(p, sp, Span(0.0, 1.0)).text
    'Hi!'
    """

    def __init__(
        self,
        bubble_picture: Picture,
        spec: SpeechBubbleSpec,
        span: Span,
        target_phrase_span: Span | None = None,
    ) -> None:
        self._bubble = bubble_picture
        self._spec = spec
        self._span = span
        self._target_span = target_phrase_span
        self._easing = SmoothStep()

    @property
    def kind(self) -> LayerKind:
        return LayerKind.TEXT

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source(self) -> str:
        return ""

    @property
    def text(self) -> str:
        return self._spec.text

    @property
    def moving(self) -> bool:
        return self._spec.pop_seconds > 0

    def comic_tag(self) -> ComicMotionTag:
        return ComicMotionTag(role="comic_speech", disruptive=False, target_phrase_span=self._target_span)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        if not self.active(t):
            return None
        w, h = size
        x0, y0, x1, y1 = self._spec.box_ratio
        return Rect(x0 * w, y0 * h, x1 * w, y1 * h)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        if not self.active(t):
            return
        w, h = canvas.size
        x0, y0, x1, y1 = self._spec.box_ratio
        u = 1.0 if self._spec.pop_seconds <= 0 else min(1.0, max(0.0, (t - self._span.start) / self._spec.pop_seconds))
        s = 0.82 + 0.18 * self._easing.value(u)
        tw = max(2, round((x1 - x0) * w * s))
        th = max(2, round((y1 - y0) * h * s))
        cx, cy = round(((x0 + x1) * 0.5) * w), round(((y0 + y1) * 0.5) * h)
        scaled = self._bubble.image.convert("RGBA").resize((tw, th), Image.Resampling.LANCZOS)
        frame = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        frame.paste(scaled, (cx - tw // 2, cy - th // 2))
        canvas.composite(frame)
