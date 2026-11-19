"""FX-22: the object caption: a short label at the top left that says what the object is and where it is (VK-74, D-121, D-123)."""
from __future__ import annotations

from collections import OrderedDict
from collections.abc import Sequence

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

    >>> ObjectCaption("Nam tuần đồ", (0.0, 4.0)).fx_id
    'FX-22'
    """
    fx_id, title = "FX-22", "Object caption"
    kind, source = LayerKind.TEXT, ""

    def __init__(self, name: str, span: Span | tuple[float, float], lines: Sequence[str] = (), edge: float = 0.4, top: float = 0.105) -> None:
        if not name.strip():
            raise VidkitError("the object caption has no name", fix="give the object's name as `name`")
        if not 0.02 <= top <= 0.9:
            raise VidkitError(f"the object caption `top` is {top}", fix="use a share of the frame height between 0.02 and 0.9")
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

    def _draw(self, size: tuple[int, int], ctx: Ctx) -> Image.Image:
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
