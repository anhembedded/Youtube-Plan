"""Extracted MasterFrame speech bubble pop-in overlay for `vidkit.comic` (VK-158)."""
from __future__ import annotations

import re

from PIL import Image, ImageChops, ImageDraw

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
        phrase = re.escape(spec.target_phrase or "")
        m = re.search(r"(?<!\w)" + phrase + r"(?!\w)", spec.text.replace("\n", " "), re.IGNORECASE) if phrase else None
        self._phrase_span: tuple[int, int] | None = (m.start(), m.end()) if m else None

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
        base_w, base_h = max(2, round((x1 - x0) * w)), max(2, round((y1 - y0) * h))
        tw, th = max(2, round(base_w * s)), max(2, round(base_h * s))
        cx, cy = round(((x0 + x1) * 0.5) * w), round(((y0 + y1) * 0.5) * h)
        base = self._bubble.image.convert("RGBA").resize((base_w, base_h), Image.Resampling.LANCZOS)
        if self._spec.text_box_ratio is not None:
            self._letter(base, t, ctx, h)
        scaled = base if (tw, th) == (base_w, base_h) else base.resize((tw, th), Image.Resampling.LANCZOS)
        frame = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        frame.paste(scaled, (cx - tw // 2, cy - th // 2))
        canvas.composite(frame)

    def _fit_size_at(self, t: float, frame_size: tuple[int, int], ctx: Ctx) -> int | None:
        """Return the fitted native pixel font size rendered inside the 1.0x bubble at time `t`."""
        if not self.active(t) or self._spec.text_box_ratio is None:
            return None
        w, h = frame_size
        x0, y0, x1, y1 = self._spec.box_ratio
        base = self._bubble.image.convert("RGBA").resize((max(2, round((x1 - x0) * w)), max(2, round((y1 - y0) * h))), Image.Resampling.LANCZOS)
        layout = self._fit_lettering(base, self._spec.text.split("\n"), ctx, h)
        return None if layout is None else layout[0].size

    def _highlight_active(self, t: float) -> bool:
        if self._phrase_span is None or self._target_span is None or t < self._target_span.start:
            return False
        return True if self._spec.hold_highlight else t < self._target_span.end

    def _letter(self, image: Image.Image, t: float, ctx: Ctx, frame_h: int) -> None:
        lines = self._spec.text.split("\n")
        layout = self._fit_lettering(image, lines, ctx, frame_h)
        if layout is None:
            return
        font, positions = layout
        draw = ImageDraw.Draw(image)
        offset = 0
        highlight = self._phrase_span if self._highlight_active(t) else None
        for line, (x, y) in zip(lines, positions):
            draw.text((x, y), line, font=font, anchor="ls", fill=(28, 22, 28, 255))
            if highlight:
                start = max(0, highlight[0] - offset)
                end = min(len(line), highlight[1] - offset)
                if start < end:
                    draw.text((x + font.getlength(line[:start]), y), line[start:end], font=font,
                              anchor="ls", fill=(150, 56, 84, 255))
            offset += len(line) + 1

    def _fit_lettering(self, image: Image.Image, lines: list[str], ctx: Ctx, frame_h: int):
        """Find the largest font whose actual ink rectangles fit `text_box_ratio` and the paper contour."""
        left, top, right, bottom = self._spec.text_box_ratio
        width, height = image.size
        area = (round(left * width), round(top * height), round(right * width), round(bottom * height))
        opacity = image.getchannel("A").point(lambda value: 255 if value >= 245 else 0)
        lightness = image.convert("L").point(lambda value: 255 if value >= 145 else 0)
        paper = ImageChops.darker(opacity, lightness)
        margins = (max(1, min(4, round(0.01 * min(width, height)))), max(1, round(0.055 * min(width, height))))
        high = area[3] - area[1]
        if self._spec.max_font_ratio is not None:
            high = min(high, max(1, round(self._spec.max_font_ratio * frame_h)))
        low, high, best = 1, max(1, high), None
        while low <= high:
            size = (low + high) // 2
            font = ctx.fonts.load_role(self._spec.font_role, size)
            positions = _ink_positions(font, lines, size, area, paper, margins)
            if positions is None:
                high = size - 1
            else:
                best = font, positions
                low = size + 1
        return best


def _ink_positions(font, lines, size, area, paper, margins):
    left, top, right, bottom = area
    edge_pad, paper_margin = margins
    if right <= left or bottom <= top:
        return None
    metrics = [font.getbbox(line, anchor="ls") for line in lines]
    leading = round(size * 1.23)
    ink_top = min(box[1] + index * leading for index, box in enumerate(metrics))
    ink_bottom = max(box[3] + index * leading for index, box in enumerate(metrics))
    baseline = round((top + bottom - ink_top - ink_bottom) / 2)
    positions = []
    pw, ph = paper.size
    for index, (x0, y0, x1, y1) in enumerate(metrics):
        x, y = round((left + right - x0 - x1) / 2), baseline + index * leading
        if x + x0 - edge_pad < left or y + y0 - edge_pad < top or x + x1 + edge_pad > right or y + y1 + edge_pad > bottom:
            return None
        pbox = (max(0, x + x0 - paper_margin), max(0, y + y0 - paper_margin), min(pw, x + x1 + paper_margin), min(ph, y + y1 + paper_margin))
        if pbox[0] == 0 or pbox[1] == 0 or pbox[2] == pw or pbox[3] == ph:
            if (x + x0 - paper_margin) < 0 or (y + y0 - paper_margin) < 0 or (x + x1 + paper_margin) > pw or (y + y1 + paper_margin) > ph:
                return None
        if x1 > x0 and y1 > y0 and paper.crop(pbox).getextrema()[0] == 0:
            return None
        positions.append((x, y))
    return positions
