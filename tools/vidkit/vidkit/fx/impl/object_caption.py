"""FX-22: the object caption: a short label at the top left that says what the object is and where it is (VK-74, D-121, D-123)."""
from __future__ import annotations

from collections import OrderedDict
from collections.abc import Sequence
import math

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Ctx, Rect, Span, VidkitError
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from .drawing import fade, wrap_text
from .ink_cache import cached_layer

__all__ = ["ObjectCaption"]


class ObjectCaption(Overlay):
    """FX-22: a short gold rule, the object's name in the serif face and under it one or more lines in the sans face (the museum and city, the accession number, where the photo
    comes from), all plain text with the theme's thin outline, no box and no background (D-121). It sits at the left margin below the source line, wraps long lines inside
    the frame and fades in and out over the span. Sizes follow the frame width on a vertical frame and its height on a horizontal one.

    With `at` (the point (x, y) of the frame as fractions of its width and height) the caption is placed beside its object instead: `align` ("left", "right" or "center") says which edge of the block sits at
    that point, the text is `size` pixels (the name; 72 on the reference frame, the lines are 60 percent of it) scaled by the frame width over the theme's reference width, so a phone reads it, and the block is pushed inside
    the theme's safe area (left and right) and 4 percent of the height from the top and bottom.

    >>> ObjectCaption("Nam tuần đồ", (0.0, 4.0)).fx_id
    'FX-22'
    """
    fx_id, title = "FX-22", "Object caption"
    kind, source = LayerKind.TEXT, ""

    def __init__(self, name: str, span: Span | tuple[float, float], lines: Sequence[str] = (), edge: float = 0.4, top: float = 0.105,
                 at: tuple[float, float] | None = None, align: str = "left", size: int | None = None) -> None:
        if not name.strip():
            raise VidkitError("the object caption has no name", fix="give the object's name as `name`")
        if not 0.02 <= top <= 0.9:
            raise VidkitError(f"the object caption `top` is {top}", fix="use a share of the frame height between 0.02 and 0.9")
        if at is not None and not (len(at) == 2 and all(0.0 <= v <= 1.0 for v in at)):
            raise VidkitError(f"the object caption `at` is {at!r}", fix="write two fractions [x, y] of the frame width and height, each from 0 to 1")
        if align not in ("left", "right", "center"):
            raise VidkitError(f"the object caption `align` is {align!r}", fix='write "left", "right" or "center"')
        if size is not None and size < 20:
            raise VidkitError(f"the object caption `size` is {size}", fix="write a size of at least 20 reference pixels, or leave it out")
        self._at, self._align, self._size = at, align, size
        self._cache: OrderedDict = OrderedDict()
        self._name, self._span, self._lines = name.strip(), Span.from_value(span), tuple(str(x).strip() for x in lines if str(x).strip())
        self._edge, self._top = edge, top

    @property
    def span(self) -> Span:
        return self._span

    @property
    def text(self) -> str:
        return " ".join((self._name, *self._lines))

    @property
    def static_spans(self) -> tuple[Span, ...]:
        s, e = self._span.start + self._edge, self._span.end - self._edge
        return (Span(s, e),) if s < e else ()

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    def _ink(self, size: tuple[int, int], ctx: Ctx) -> Image.Image:
        """The caption is drawn once per frame size and context, then reused (EPIC-014A)."""
        return cached_layer(self._cache, size, (ctx.theme, ctx.fonts, ctx.text), lambda: self._draw(size, ctx), 2)

    def _draw_placed(self, frame: tuple[int, int], ctx: Ctx) -> Image.Image:
        """The caption beside its object: rows of text wrapped to at most 38 percent of the width, the block set at `at` by `align` and pushed inside the safe area."""
        w, h = frame
        th, k = ctx.theme, frame[0] / ctx.theme.reference_width
        name_px = self._size or 72
        name_font, line_font = ctx.fonts.load_role("serif_semibold", max(20, round(name_px * k))), ctx.fonts.load_role("sans", max(18, round(name_px * 0.6 * k)))
        stroke = max(1, round(3 * k))
        left, right = math.ceil(th.safe_left * k) + stroke, math.floor(th.safe_right * k) - stroke
        room = min(right - left, 0.38 * w)
        rows = [(ln, name_font, 1.2) for ln in wrap_text(self._name, name_font, room)] + [(ln, line_font, 1.45) for raw in self._lines for ln in wrap_text(raw, line_font, room)]
        bar_w = min(round(72 * k), max(1, right - left))
        block_w = max(bar_w, max(f.getlength(t) for t, f, _ in rows))
        block_h = round(18 * k) + sum(round(f.size * step) for _, f, step in rows)
        ax, ay = self._at[0] * w, self._at[1] * h
        x = ax if self._align == "left" else ax - block_w if self._align == "right" else ax - block_w / 2
        x, y = min(max(x, left), max(left, right - block_w)), min(max(ay, 0.04 * h), max(0.04 * h, 0.96 * h - block_h))
        layer = Image.new("RGBA", frame, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        bar_x = x if self._align == "left" else x + block_w - bar_w if self._align == "right" else x + (block_w - bar_w) / 2
        bar = (bar_x, y, bar_x + bar_w, y + max(3, round(5 * k)))
        d.rectangle((bar[0] - stroke, bar[1] - stroke, bar[2] + stroke, bar[3] + stroke), fill=th.stroke + (255,))
        d.rectangle(bar, fill=th.accent + (255,))
        y += round(18 * k)
        px, anchor = (x, "lt") if self._align == "left" else (x + block_w, "rt") if self._align == "right" else (x + block_w / 2, "mt")
        for text, font, step in rows:
            d.text((px, y), text, font=font, fill=th.text + (255,), stroke_width=stroke, stroke_fill=th.stroke + (255,), anchor=anchor)
            y += round(font.size * step)
        return layer

    def _draw(self, size: tuple[int, int], ctx: Ctx) -> Image.Image:
        if self._at is not None:
            return self._draw_placed(size, ctx)
        w, h = size
        k = w / ctx.theme.reference_width if h > w else h / ctx.theme.reference_width
        th = ctx.theme
        x, y = round(64 * k), round(self._top * h)
        room = w - 2 * x
        name_font, line_font = ctx.fonts.load_role("serif_semibold", max(32, round(54 * k))), ctx.fonts.load_role("sans", max(30, round(32 * k)))
        stroke = max(1, round(3 * k))
        layer = Image.new("RGBA", size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        bar = (x, y, x + round(72 * k), y + max(3, round(5 * k)))
        d.rectangle((bar[0] - stroke, bar[1] - stroke, bar[2] + stroke, bar[3] + stroke), fill=th.stroke + (255,))          # the same thin outline as the text, so the rule shows on any picture
        d.rectangle(bar, fill=th.accent + (255,))
        y += round(18 * k)
        for text, font, step in [(ln, name_font, 1.2) for ln in wrap_text(self._name, name_font, room)] + [(ln, line_font, 1.45) for raw in self._lines for ln in wrap_text(raw, line_font, room)]:
            d.text((x, y), text, font=font, fill=th.text + (255,), stroke_width=stroke, stroke_fill=th.stroke + (255,), anchor="lt")
            y += round(font.size * step)
        return layer

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        if self.amount(t) <= 0:
            return None
        return ctx.text.ink_bounds(self._ink(size, ctx))

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a > 0:
            canvas.composite(self._ink(canvas.size, ctx), a)

    def clear_cache(self) -> None:
        """Clears transient caption ink cache (PRB-5, EPIC-016F)."""
        self._cache.clear()
