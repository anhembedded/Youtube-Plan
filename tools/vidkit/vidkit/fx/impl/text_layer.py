"""A caption that fades in, drawn on a transparent layer (VK-05)."""
from __future__ import annotations

from vidkit.core import Canvas, Ctx, TextStyle
from vidkit.scene import Layer

__all__ = ["TextLayer"]


class TextLayer(Layer):
    """One centred line at the title band of the theme; sizes scale with the frame width relative to the theme's reference width.

    >>> TextLayer("Hello", (0.0, 2.0)).kind
    'text'
    """
    kind = "text"
    source = ""

    def __init__(self, text: str, span: tuple[float, float], fade: float = 0.3, base_size: int = 64) -> None:
        self._text, self._span, self._fade, self._base = text, span, fade, base_size

    @property
    def text(self) -> str:
        return self._text

    @property
    def span(self) -> tuple[float, float]:
        return self._span

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        w, h = canvas.size
        opacity = min(1.0, (t - self._span[0]) / self._fade) if self._fade > 0 else 1.0
        font = ctx.fonts.load(max(8, round(self._base * w / ctx.theme.reference_width)), bold=True)
        layer = ctx.text.render(canvas.size, self._text, font, (w / 2, ctx.theme.title_y * h / ctx.theme.reference_height), TextStyle(ctx.theme.text, 255, ctx.theme.stroke,
                                max(1, round(3 * w / ctx.theme.reference_width))))
        canvas.composite(layer, opacity)
