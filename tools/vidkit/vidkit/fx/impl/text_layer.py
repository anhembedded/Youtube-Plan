"""A caption that fades in, drawn on a transparent layer (VK-05)."""
from __future__ import annotations

from vidkit.core import Canvas, Ctx, Rect, TextStyle

from ..contracts.ink_layer import InkLayer

__all__ = ["TextLayer"]


class TextLayer(InkLayer):
    """A title centred on the title band of the theme: wrapped to the safe zone over as many lines as it needs and shrunk (to 60 percent) when a single word is
    still too wide; sizes scale with the frame width relative to the theme's reference width.

    >>> TextLayer("Hello", (0.0, 2.0)).kind
    'text'
    """
    kind = "text"
    source = ""

    def __init__(self, text: str, span: tuple[float, float], fade: float = 0.3, base_size: int = 64) -> None:
        super().__init__()
        self._text, self._span, self._fade, self._base = text, span, fade, base_size

    @property
    def text(self) -> str:
        return self._text

    @property
    def span(self) -> tuple[float, float]:
        return self._span

    def _draw(self, size: tuple[int, int], ctx: Ctx):
        w, h = size
        k = w / ctx.theme.reference_width
        room = (ctx.theme.safe_right - ctx.theme.safe_left) * k
        pixels = max(8, round(self._base * k))
        font = ctx.fonts.load(pixels, bold=True)
        lines = ctx.text.wrap(self._text, font, room)
        while pixels > max(8, round(self._base * k * 0.6)) and ctx.text.measure(lines, font)[0] > room:      # one word too wide: shrink, to 60 percent at most
            pixels -= 1
            font = ctx.fonts.load(pixels, bold=True)
            lines = ctx.text.wrap(self._text, font, room)
        style = TextStyle(ctx.theme.text, 255, ctx.theme.stroke, max(1, round(3 * k)))
        return ctx.text.render_lines(size, lines, font, (w / 2, ctx.theme.title_y * h / ctx.theme.reference_height), style, 1.15)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        return self._ink("text", size, ctx, lambda: self._draw(size, ctx)).bounds

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        opacity = max(0.0, min(1.0, (t - self._span[0]) / self._fade)) if self._fade > 0 else 1.0
        self._show(canvas, self._ink("text", canvas.size, ctx, lambda: self._draw(canvas.size, ctx)), opacity)
