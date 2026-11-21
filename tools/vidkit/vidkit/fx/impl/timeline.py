"""FX-15: a vertical timeline that draws itself."""
from __future__ import annotations

from collections import OrderedDict
from collections.abc import Sequence

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Ctx, Rect, Span, TextStyle, VidkitError
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from .drawing import check_positive, ease, fade
from .ink_cache import cached_layer

__all__ = ["Timeline"]


class Timeline(Overlay):
    """A line that draws itself from the first entry down to the last, each entry a dot with a heading (a date) and a line under it, and an optional big
    figure with its caption in the middle of the line once it is drawn. With `cursor=(start, end)` (scene seconds) a bright marker runs the length of the line in that time:
    each entry stays dim until the marker reaches it and then lights (VK-81). A translucent panel of the theme's background colour keeps the text legible over any
    picture. Positions are fractions of the frame (`x` of the width, the line from `top` to `bottom` of the height).

    >>> Timeline([("1st", "first thing"), ("2nd", "second thing")], (0.0, 4.0)).fx_id
    'FX-15'
    """
    fx_id, title = "FX-15", "Timeline"
    RIGHT = 0.95          # the right edge of the text as a fraction of the width: a longer line is wrapped, so the bounds hold
    kind, source = LayerKind.TEXT, ""

    def __init__(self, entries: Sequence[tuple[str, str]], span: Span | tuple[float, float], figure: tuple[str, str] | None = None, x: float = 0.28, top: float = 0.30,
                 bottom: float = 0.62, grow: float = 1.6, edge: float = 0.4, panel: float = 0.82, cursor: tuple[float, float] | None = None,
                 orientation: str = "vertical") -> None:
        if len(entries) < 2:
            raise VidkitError("FX-15 needs at least two entries", fix="write two or more [heading, line] entries")
        check_positive(grow, "grow", "FX-15")
        if orientation not in ("vertical", "horizontal"):
            raise VidkitError("FX-15 has an invalid orientation", fix="use vertical or horizontal")
        if cursor is not None and (len(cursor) != 2 or not cursor[1] > cursor[0]):
            raise VidkitError(f"FX-15 `cursor` {tuple(cursor)} does not run forward", fix="write cursor as [start, end] with end after start, in scene seconds")
        self._cursor = None if cursor is None else (float(cursor[0]), float(cursor[1]))
        self._orientation = orientation
        self._entries, self._span, self._figure, self._x, self._top, self._bottom = tuple(entries), Span.from_value(span), figure, x, top, bottom
        self._grow, self._edge, self._panel = grow, edge, panel
        self._cache: OrderedDict = OrderedDict()

    @property
    def span(self) -> Span:
        return self._span

    @property
    def text(self) -> str:
        return " ".join(f"{head} {sub}" for head, sub in self._entries) + (f" {self._figure[0]} {self._figure[1]}" if self._figure else "")

    @property
    def moving(self) -> bool:
        return True

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        if self.amount(t) <= 0:
            return None
        if self._orientation == "horizontal":
            return ctx.text.ink_bounds(self._paint_horizontal(size, ctx, 1.0, 1.0, self.cursor_at(t), panel=False))
        w, h = size
        k = w / ctx.theme.reference_width
        return Rect(w * self._x - 40 * k, h * self._top - 90 * k, w * self.RIGHT, h * self._bottom + 120 * k)

    @property
    def static_spans(self) -> tuple[Span, ...]:
        s = self._span.start + max(self._edge, self._grow)
        e = self._span.end - self._edge
        if self._cursor is None:
            return (Span(s, e),) if s < e else ()
        parts = ((s, min(e, self._cursor[0])), (max(s, self._cursor[1]), e))
        return tuple(Span(a, b) for a, b in parts if a < b)

    def cursor_at(self, t: float) -> float:
        """Where the cursor is along the line at `t`: 0 at the first entry (and before it starts), 1 at the last (and after it ends)."""
        if self._cursor is None:
            return 1.0
        return max(0.0, min(1.0, (t - self._cursor[0]) / (self._cursor[1] - self._cursor[0])))

    def clear_cache(self) -> None:
        self._cache.clear()

    def _paint_layer(self, size: tuple[int, int], ctx: Ctx, drawn: float, a: float, cursor: float | None = None) -> Image.Image:
        if self._orientation == "horizontal":
            return self._paint_horizontal(size, ctx, drawn, a, cursor)
        w, h = size
        k = w / ctx.theme.reference_width
        layer = Image.new("RGBA", size, ctx.theme.background + (round(255 * self._panel * a),))
        draw, colour = ImageDraw.Draw(layer), ctx.theme.accent + (round(255 * a),)
        x, y0, y1 = w * self._x, h * self._top, h * self._bottom
        draw.line([(x, y0), (x, y0 + (y1 - y0) * drawn)], fill=colour, width=max(3, round(8 * k)))
        n = len(self._entries)
        for i, (head, sub) in enumerate(self._entries):
            y = y0 + (y1 - y0) * i / (n - 1)
            lit = ease((drawn * (n - 1) - i + 1) / 1.0) if i else 1.0
            if cursor is not None:
                lit *= 0.35 + 0.65 * ease((cursor * (n - 1) - i + 0.35) / 0.35)
            r = 22 * k
            draw.ellipse((x - r, y - r, x + r, y + r), fill=ctx.theme.accent + (round(255 * a * lit),))
            self._text(layer, ctx, head, (x + 60 * k, y - 28 * k), 48, True, a * lit, k)
            self._text(layer, ctx, sub, (x + 60 * k, y + 28 * k), 38, False, a * lit, k)
        if cursor is not None:
            cy, r = y0 + (y1 - y0) * cursor, 30 * k
            draw.ellipse((x - r * 1.9, cy - r * 1.9, x + r * 1.9, cy + r * 1.9), fill=ctx.theme.text + (round(70 * a),))
            draw.ellipse((x - r, cy - r, x + r, cy + r), fill=ctx.theme.text + (round(255 * a),), outline=ctx.theme.accent + (round(255 * a),), width=max(2, round(5 * k)))
        if self._figure:
            c = ease((drawn - 0.85) / 0.15)
            self._text(layer, ctx, self._figure[0], (x + 90 * k, (y0 + y1) / 2 - 30 * k), 92, True, a * c, k, accent=True)
            self._text(layer, ctx, self._figure[1], (x + 90 * k, (y0 + y1) / 2 + 52 * k), 38, False, a * c, k)
        return layer

    def _paint_horizontal(self, size: tuple[int, int], ctx: Ctx, drawn: float, a: float, cursor: float | None,
                          panel: bool = True) -> Image.Image:
        w, h = size
        k = w / ctx.theme.reference_width
        layer = Image.new("RGBA", size, ctx.theme.background + (round(255 * self._panel * a) if panel else 0,))
        draw = ImageDraw.Draw(layer)
        count, y = len(self._entries), h * .42
        cell = w * .88 / count
        left = w * .06 + cell / 2
        reach = (count - 1) * cell
        colour = ctx.theme.accent + (round(255 * a),)
        draw.line((left, y, left + reach * drawn, y), fill=colour, width=max(2, round(6 * k)))
        for i, (heading, detail) in enumerate(self._entries):
            x = left + cell * i
            lit = 1.0 if cursor is None else .35 + .65 * ease((cursor * (count - 1) - i + .35) / .35)
            lit *= ease(drawn * (count - 1) - i + 1)
            r = max(3, round(15 * k))
            draw.ellipse((x - r, y - r, x + r, y + r), fill=ctx.theme.accent + (round(255 * a * lit),))
            self._horizontal_label(layer, ctx, heading, (x, y - 56 * k), cell, a * lit, 40 * k, True)
            self._horizontal_label(layer, ctx, detail, (x, y + 70 * k), cell, a * lit, 32 * k, False)
        if cursor is not None:
            x, r = left + reach * cursor, max(4, round(20 * k))
            draw.ellipse((x - r, y - r, x + r, y + r), fill=ctx.theme.text + (round(255 * a),), outline=colour, width=max(1, round(3 * k)))
        if self._figure:
            self._horizontal_label(layer, ctx, " · ".join(self._figure), (w / 2, h * .73), w * .8, a * drawn, 42 * k, True)
        return layer

    @staticmethod
    def _horizontal_label(layer, ctx, text, centre, room, amount, pixels, bold) -> None:
        font = ctx.fonts.load(max(8, round(pixels)), bold=bold)
        lines = ctx.text.wrap(text, font, room * .87)
        style = TextStyle(ctx.theme.text, round(255 * amount), ctx.theme.stroke, max(1, round(pixels / 24)))
        ctx.text.render_lines(layer.size, lines, font, centre, style).composite_onto(layer)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a <= 0:
            return
        drawn = ease((t - self._span[0]) / self._grow)
        if self._cursor is not None:
            canvas.composite(self._paint_layer(canvas.size, ctx, drawn, a, self.cursor_at(t)))
            return
        if a >= 1.0 and drawn >= 1.0:
            patch = cached_layer(self._cache, canvas.size, (ctx.theme, ctx.fonts, ctx.text),
                                 lambda: self._paint_layer(canvas.size, ctx, 1.0, 1.0), limit=2)
            canvas.composite(patch)
            return
        canvas.composite(self._paint_layer(canvas.size, ctx, drawn, a))

    @staticmethod
    def _text(layer: Image.Image, ctx: Ctx, text: str, at: tuple[float, float], size: int, bold: bool, amount: float, k: float, accent: bool = False) -> None:
        if amount <= 0:
            return
        font = ctx.fonts.load(max(8, round(size * k)), bold=bold)
        style = TextStyle(ctx.theme.accent if accent else ctx.theme.text, round(255 * amount), ctx.theme.stroke, max(1, round(2 * k)))
        for j, line in enumerate(ctx.text.wrap(text, font, max(1.0, layer.size[0] * Timeline.RIGHT - at[0]), balance=False)):
            width = ctx.text.measure([line], font)[0]
            patch = ctx.text.render(layer.size, line, font, (at[0] + width / 2, at[1] + j * 1.15 * size * k), style)
            patch.composite_onto(layer)
