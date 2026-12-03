"""Stylized comic SFX text layer for `vidkit.comic` (VK-158)."""
from __future__ import annotations

from vidkit.core import Canvas, Ctx, Rect, Span, TextShadow, TextStyle
from vidkit.scene import LayerKind

from ..contracts import ComicSpeechRenderer
from ..models import ComicMotionTag, SfxTextSpec

__all__ = ["ComicSfxTextLayer"]


class ComicSfxTextLayer(ComicSpeechRenderer):
    """Renders stylized comic SFX lettering (`SPLASH!`, `TAP!`) and flags `disruptive=True` for QA.

    >>> from vidkit.core import Span
    >>> ComicSfxTextLayer(SfxTextSpec("SPLASH!", (0.5, 0.3)), Span(0.0, 1.0)).comic_tag().disruptive
    True
    """

    def __init__(self, spec: SfxTextSpec, span: Span) -> None:
        self._spec = spec
        self._span = span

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
        return ComicMotionTag(role="comic_fx", disruptive=True)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        if not self.active(t):
            return None
        w, h = size
        cx, cy = self._spec.anchor_ratio[0] * w, self._spec.anchor_ratio[1] * h
        half_w = max(20.0, len(self._spec.text) * 0.03 * w * self._spec.scale)
        half_h = max(14.0, 0.05 * h * self._spec.scale)
        return Rect(max(0.0, cx - half_w), max(0.0, cy - half_h), min(float(w), cx + half_w), min(float(h), cy + half_h))

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        if not self.active(t):
            return
        w, h = canvas.size
        cx = round(self._spec.anchor_ratio[0] * w)
        cy = round(self._spec.anchor_ratio[1] * h)
        font_sz = max(16, round(0.065 * h * self._spec.scale))
        font = ctx.fonts.load(font_sz, bold=True)
        style = TextStyle((255, 214, 52), stroke=(20, 16, 12), stroke_width=4, shadow=TextShadow((3, 3), 160, 4, 0))
        patch = ctx.text.render((w, h), self._spec.text, font, (cx, cy), style)
        canvas.composite(patch)
