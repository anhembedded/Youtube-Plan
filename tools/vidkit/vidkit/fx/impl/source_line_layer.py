"""The on-screen source line every picture needs (CH-9 item 7, VK-16)."""
from __future__ import annotations

from collections import OrderedDict

from vidkit.core import Canvas, Ctx, Rect, Span, TextStyle
from vidkit.scene import Layer, LayerKind

from .ink_cache import cached_layer

__all__ = ["SourceLineLayer"]


class SourceLineLayer(Layer):
    """A small fixed line near the top of the frame.

    >>> SourceLineLayer("The Met", (0.0, 2.0)).kind.value
    'source_line'
    """
    kind = LayerKind.SOURCE_LINE
    source = ""

    def __init__(self, text: str, span: Span | tuple[float, float], base_size: int = 30) -> None:
        self._cache: OrderedDict = OrderedDict()
        self._text, self._span, self._base = text, Span.from_value(span), base_size

    @property
    def text(self) -> str:
        return self._text

    @property
    def span(self) -> Span:
        return self._span

    @property
    def static_spans(self) -> tuple[Span, ...]:
        return (self._span,)

    def _ink(self, size: tuple[int, int], ctx: Ctx):
        """The layer is drawn once per frame size and context, then reused (EPIC-014A)."""
        return cached_layer(self._cache, size, (ctx.theme, ctx.fonts, ctx.text), lambda: self._draw(size, ctx), 2)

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
        return ctx.text.ink_bounds(self._ink(size, ctx))

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        canvas.composite(self._ink(canvas.size, ctx))

    def clear_cache(self) -> None:
        """Clears transient source line ink cache (PRB-5, EPIC-016F)."""
        self._cache.clear()
