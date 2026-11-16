"""The on-screen source line every picture needs (CH-9 item 7, VK-16)."""
from __future__ import annotations

from vidkit.core import Canvas, Ctx, Rect, TextStyle

from ..contracts.ink_layer import InkLayer

__all__ = ["SourceLineLayer"]


class SourceLineLayer(InkLayer):
    """A small fixed line near the top of the frame.

    >>> SourceLineLayer("The Met", (0.0, 2.0)).kind
    'source_line'
    """
    kind = "source_line"
    source = ""

    def __init__(self, text: str, span: tuple[float, float], base_size: int = 30) -> None:
        super().__init__()
        self._text, self._span, self._base = text, span, base_size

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
        font = ctx.fonts.load(pixels, bold=False)
        while pixels > max(8, round(self._base * k * 0.6)) and ctx.text.measure([self._text], font)[0] > room:      # shrink to fit, to 60 percent at most
            pixels -= 1
            font = ctx.fonts.load(pixels, bold=False)
        style = TextStyle(ctx.theme.text, 255, ctx.theme.stroke, max(1, round(2 * k)))
        return ctx.text.render(size, self._text, font, (w / 2, ctx.theme.source_y * h / ctx.theme.reference_height), style)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        return self._ink("line", size, ctx, lambda: self._draw(size, ctx)).bounds

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        self._show(canvas, self._ink("line", canvas.size, ctx, lambda: self._draw(canvas.size, ctx)))
