"""The on-screen source line every picture needs (CH-9 item 7, VK-16)."""
from __future__ import annotations

from collections import OrderedDict

from vidkit.core import Canvas, Ctx, Rect, Span, TextStyle, VidkitError
from vidkit.scene import Layer, LayerKind

from .column_span import column_span
from .ink_cache import cached_layer

__all__ = ["SourceLineLayer"]


class SourceLineLayer(Layer):
    """A small fixed line near the top of the frame, centred on it. `y` (a share of the frame height, None for the theme's `source_y`) moves it, for a page whose first row of text sits at the top; `column`
    ("left", "right" or a pair of fractions of the frame width) centres it in that strip and fits it there, so two pictures side by side each carry their own line.

    >>> SourceLineLayer("The Met", (0.0, 2.0)).kind.value
    'source_line'
    """
    kind = LayerKind.SOURCE_LINE
    source = ""

    def __init__(self, text: str, span: Span | tuple[float, float], base_size: int = 30, y: float | None = None, column: str | tuple[float, float] | None = None) -> None:
        if y is not None and not 0.0 < y < 1.0:
            raise VidkitError(f"the source line `y` is {y}", fix="write a share of the frame height between 0 and 1, or leave it out for the theme's `source_y`")
        self._cache: OrderedDict = OrderedDict()
        self._text, self._span, self._base, self._y = text, Span.from_value(span), base_size, y
        self._column = column_span(column, "the source line")

    @property
    def text(self) -> str:
        return self._text

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source_column(self) -> tuple[float, float] | None:
        return self._column

    @property
    def static_spans(self) -> tuple[Span, ...]:
        return (self._span,)

    def _ink(self, size: tuple[int, int], ctx: Ctx):
        """The layer is drawn once per frame size and context, then reused (EPIC-014A)."""
        return cached_layer(self._cache, size, (ctx.theme, ctx.fonts, ctx.text), lambda: self._draw(size, ctx), 2)

    def _draw(self, size: tuple[int, int], ctx: Ctx):
        w, h = size
        k = w / ctx.theme.reference_width
        lo, hi = self._column or (0.0, 1.0)
        room = (ctx.theme.safe_right - ctx.theme.safe_left) * k if self._column is None else (hi - lo) * w - 2 * round(24 * k)
        pixels = max(8, round(self._base * k))
        font = ctx.fonts.load(pixels, bold=False)
        while pixels > max(8, round(self._base * k * 0.6)) and ctx.text.measure([self._text], font)[0] > room:      # shrink to fit, to 60 percent at most
            pixels -= 1
            font = ctx.fonts.load(pixels, bold=False)
        style = TextStyle(ctx.theme.text, 255, ctx.theme.stroke, max(1, round(2 * k)))
        y = self._y * h if self._y is not None else ctx.theme.source_y * h / ctx.theme.reference_height
        x = (lo + hi) / 2 * w
        if self._column is None or ctx.text.measure([self._text], font)[0] <= room:
            return ctx.text.render(size, self._text, font, (x, y), style)
        lines = ctx.text.wrap(self._text, font, max(1, room), balance=False)
        width, height = ctx.text.measure(lines, font)
        while pixels > 1 and (width > room or height > h - 2 * style.stroke_width):
            pixels -= 1
            font = ctx.fonts.load(pixels, bold=False)
            lines = ctx.text.wrap(self._text, font, max(1, room), balance=False)
            width, height = ctx.text.measure(lines, font)
        padding = height / 2 + style.stroke_width
        return ctx.text.render_lines(size, lines, font, (x, max(padding, min(y, h - padding))), style)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        return ctx.text.ink_bounds(self._ink(size, ctx))

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        canvas.composite(self._ink(canvas.size, ctx))

    def clear_cache(self) -> None:
        """Clears transient source line ink cache (PRB-5, EPIC-016F)."""
        self._cache.clear()
