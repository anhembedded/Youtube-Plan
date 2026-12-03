"""Vector comic speech bubble renderer for `vidkit.comic` (VK-158)."""
from __future__ import annotations

import math

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Ctx, Rect, Span, TextStyle
from vidkit.scene import LayerKind

from ..contracts import ComicSpeechRenderer
from ..models import ComicMotionTag, SpeechBubbleSpec

__all__ = ["VectorSpeechBubbleLayer"]


def _draw_bubble_shape(draw: ImageDraw.ImageDraw, rect: tuple[int, int, int, int], spec: SpeechBubbleSpec) -> None:
    x0, y0, x1, y1 = rect
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    fill = (255, 252, 244, 248)
    outline = (22, 22, 26, 255)
    if spec.style == "spiky_shout":
        rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
        pts = [(cx + rx * (1.1 if i % 2 == 0 else 0.92) * math.cos(2 * math.pi * i / 28),
                cy + ry * (1.1 if i % 2 == 0 else 0.92) * math.sin(2 * math.pi * i / 28)) for i in range(28)]
        draw.polygon(pts, fill=fill, outline=outline, width=3)
    elif spec.style == "deadpan_minimal":
        draw.rectangle([x0, y0, x1, y1], fill=(248, 248, 250, 235), outline=outline, width=2)
    elif spec.style == "dashed_whisper":
        draw.rounded_rectangle([x0, y0, x1, y1], radius=max(8, (y1 - y0) // 5), fill=(252, 252, 255, 235))
        for seg in range(0, max(1, (x1 - x0)), 14):
            draw.line([(x0 + seg, y0), (min(x1, x0 + seg + 8), y0)], fill=outline, width=2)
            draw.line([(x0 + seg, y1), (min(x1, x0 + seg + 8), y1)], fill=outline, width=2)
    elif spec.style == "cloud_thought":
        rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
        for i in range(10):
            ang = 2 * math.pi * i / 10
            bx, by = cx + rx * 0.72 * math.cos(ang), cy + ry * 0.72 * math.sin(ang)
            draw.ellipse([bx - rx * 0.34, by - ry * 0.34, bx + rx * 0.34, by + ry * 0.34], fill=fill, outline=outline, width=2)
        draw.ellipse([x0 + 6, y0 + 6, x1 - 6, y1 - 6], fill=fill)
    elif spec.style == "hesitation":
        pts = [(x0 + 4, y0), (x1, y0 + 4), (x1 - 4, y1), (x0, y1 - 4)]
        draw.polygon(pts, fill=fill, outline=outline, width=2)
    else:
        draw.rounded_rectangle([x0, y0, x1, y1], radius=max(8, (y1 - y0) // 5), fill=fill, outline=outline, width=3)


class VectorSpeechBubbleLayer(ComicSpeechRenderer):
    """Renders 6 comic speech bubble styles synchronously and reports `Layer.text` and `bounds`.

    >>> from vidkit.core import Span
    >>> sp = SpeechBubbleSpec(style="normal", text="Hi!", box_ratio=(0.1, 0.1, 0.5, 0.3))
    >>> VectorSpeechBubbleLayer(sp, Span(0.0, 1.0)).text
    'Hi!'
    """

    def __init__(
        self,
        spec: SpeechBubbleSpec,
        span: Span,
        target_phrase_span: Span | None = None,
    ) -> None:
        self._spec = spec
        self._span = span
        self._target_span = target_phrase_span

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
        px0, py0, px1, py1 = round(x0 * w), round(y0 * h), round(x1 * w), round(y1 * h)
        overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(overlay)
        _draw_bubble_shape(d, (px0, py0, px1, py1), self._spec)
        if self._spec.tail_tip_ratio is not None and self._spec.style != "deadpan_minimal":
            tx, ty = round(self._spec.tail_tip_ratio[0] * w), round(self._spec.tail_tip_ratio[1] * h)
            bx = max(px0 + 16, min(px1 - 16, (px0 + px1) // 2))
            d.polygon([(bx - 10, py1 - 2), (bx + 10, py1 - 2), (tx, ty)], fill=(255, 252, 244, 248), outline=(22, 22, 26, 255), width=2)
        canvas.composite(overlay)
        font_sz = max(12, round((py1 - py0) * 0.28))
        font = ctx.fonts.load(font_sz, bold=True)
        patch = ctx.text.render((w, h), self._spec.text, font, ((px0 + px1) // 2, (py0 + py1) // 2), TextStyle((20, 20, 24)))
        canvas.composite(patch)
