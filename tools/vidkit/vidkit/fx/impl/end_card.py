"""FX-21: the museum record end card: a label card with the object's fields and a Follow bar (VK-73, CH-9, D-062, D-066)."""
from __future__ import annotations

from collections import OrderedDict
from collections.abc import Sequence

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Ctx, Rect, Span, VidkitError
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from .drawing import draw_spaced, draw_spaced_on_baseline, fade, wrap_text
from .ink_cache import cached_layer

__all__ = ["EndCard"]


class EndCard(Overlay):
    """FX-21: the closing record card of a video: eyebrow, title, subtitle, a grid of fields (label and value), the museum, the credit line, the promise of the channel and
    a Follow bar. Text sizes follow the frame (at least 40 px on a vertical frame and 28 px on a horizontal one, CR-2); the card sits at the bottom, full width when vertical
    and at the left when horizontal.

    >>> EndCard("Nam tuần đồ", (0.0, 4.0)).fx_id
    'FX-21'
    """
    fx_id, title = "FX-21", "End card"
    kind, source = LayerKind.TEXT, ""

    def __init__(self, title: str, span: Span | tuple[float, float], eyebrow: str = "", subtitle: str = "", fields: Sequence[tuple[str, str]] = (), museum: str = "",
                 credit: str = "", promise: str = "", follow: str = "", edge: float = 0.4, bottom: float = 0.93) -> None:
        if not title.strip():
            raise VidkitError("the end card has no title", fix="give the object's name as `title`")
        if not 0.3 <= bottom <= 1.0:
            raise VidkitError(f"the end card `bottom` is {bottom}", fix="use a share of the frame height between 0.3 and 1")
        self._title, self._span, self._eyebrow, self._subtitle = title.strip(), Span.from_value(span), eyebrow.strip(), subtitle.strip()
        self._fields = tuple((str(a).strip(), str(b).strip()) for a, b in fields)
        self._museum, self._credit, self._promise, self._follow = museum.strip(), credit.strip(), promise.strip(), follow.strip()
        self._edge, self._bottom = edge, bottom
        self._cache: OrderedDict = OrderedDict()

    @property
    def span(self) -> Span:
        return self._span

    @property
    def text(self) -> str:
        return " ".join(p for p in (self._eyebrow, self._title, self._subtitle, *(f"{a} {b}" for a, b in self._fields), self._museum, self._credit, self._promise, self._follow) if p)

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    def _scale(self, size: tuple[int, int], ctx: Ctx) -> tuple[float, int, int]:
        w, h = size
        k = w / ctx.theme.reference_width if h > w else h / ctx.theme.reference_width
        floor = 40 if h > w else 32
        return k, floor, round(floor * 1.45)

    def _blocks(self, size: tuple[int, int], ctx: Ctx, inner: float) -> list[tuple[str, str, object, int]]:
        """The rows of the card, top to bottom: (kind, text, font, height in px)."""
        w, h = size
        k, floor, step = self._scale(size, ctx)
        sz = lambda base: max(floor, round(base * k))
        role = ctx.fonts.load_role
        rows: list[tuple[str, str, object, int]] = []
        if self._eyebrow:
            f = role("sans_bold", floor)
            rows.append(("eyebrow", self._eyebrow.upper(), f, round(f.size * 1.6)))
        f = role("serif_semibold", sz(60 if h > w else 52))
        rows += [("title", ln, f, round(f.size * 1.2)) for ln in wrap_text(self._title, f, inner)]
        if self._subtitle:
            f = role("serif_italic", floor)
            rows += [("subtitle", ln, f, step) for ln in wrap_text(self._subtitle, f, inner)]
        if self._fields:
            rows.append(("rule", "", None, round(step * 0.5)))
            lab, val = role("sans_bold", floor), role("serif", floor)
            for a, b in self._fields:
                lines = wrap_text(b, val, inner * 0.56) or [""]
                rows.append(("field", a.upper() + "\t" + "\n".join(lines), (lab, val), round(step * 1.1) * len(lines)))
        rows += self._tail(floor, step, inner, ctx)
        return rows

    def _tail(self, floor: int, step: int, inner: float, ctx: Ctx) -> list[tuple[str, str, object, int]]:
        role = ctx.fonts.load_role
        rows: list[tuple[str, str, object, int]] = [("rule", "", None, round(step * 0.5))]
        for text, kind, name in ((self._museum, "museum", "sans"), (self._credit, "credit", "sans")):
            if text:
                f = role(name, floor)
                rows += [(kind, ln, f, step) for ln in wrap_text(text, f, inner)]
        if self._promise:
            f = role("serif_italic", floor)
            rows += [("promise", ln, f, step) for ln in wrap_text(self._promise, f, inner)]
        return rows

    def _geometry(self, size: tuple[int, int], ctx: Ctx):
        w, h = size
        k, floor, step = self._scale(size, ctx)
        pad = max(24, round(44 * k))
        x0 = round(ctx.theme.safe_left * k) // 2 if h > w else round(w * 0.06)
        x1 = w - x0 if h > w else round(w * 0.64)
        rows = self._blocks(size, ctx, (x1 - x0) - 2 * pad - round(10 * k))
        card_h = sum(r[3] for r in rows) + 2 * pad
        bar_h = round(floor * 2.4) if self._follow else 0
        y1 = round(h * self._bottom) - bar_h
        return (x0, y1 - card_h, x1, y1), rows, pad, bar_h, k, floor

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        if self.amount(t) <= 0:
            return None
        box, _, _, bar_h, _, _ = self._geometry(size, ctx)
        return Rect(box[0], max(box[1], 0), box[2], box[3] + bar_h)

    @property
    def static_spans(self) -> tuple[Span, ...]:
        s, e = self._span.start + self._edge, self._span.end - self._edge
        return (Span(s, e),) if s < e else ()

    def clear_cache(self) -> None:
        self._cache.clear()

    def _paint_layer(self, size: tuple[int, int], ctx: Ctx, a: float) -> Image.Image:
        box, rows, pad, bar_h, k, floor = self._geometry(size, ctx)
        layer = Image.new("RGBA", size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        x0, y0, x1, y1 = box
        th, al = ctx.theme, lambda col, v=1.0: col + (round(255 * a * v),)
        d.rectangle(box, fill=al(th.paper), outline=al(th.rule, 0.86), width=max(1, round(th.rule_weight * k)))
        d.rectangle((x0, y0, x0 + max(6, round(8 * k)), y1), fill=al(th.accent))
        self._draw_rows(d, rows, (x0 + pad + round(8 * k), y0 + pad, x1 - pad), ctx, al, floor)
        if self._follow:
            self._draw_bar(d, (x0, y1, x1, y1 + bar_h), (x0 + pad + round(8 * k), x1 - pad), ctx, al, floor)
        return layer

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a <= 0:
            return
        if a >= 1.0:
            patch = cached_layer(self._cache, canvas.size, (ctx.theme, ctx.fonts, ctx.text),
                                 lambda: self._paint_layer(canvas.size, ctx, 1.0), limit=2)
            canvas.composite(patch)
            return
        canvas.composite(self._paint_layer(canvas.size, ctx, a))

    def _draw_rows(self, d: ImageDraw.ImageDraw, rows, origin: tuple[int, int, int], ctx: Ctx, al, floor: int) -> None:
        x, y, xr = origin
        th = ctx.theme
        colour = {"eyebrow": th.accent_deep, "title": th.ink, "subtitle": th.rule, "museum": th.ink, "credit": th.rule, "promise": th.ink}
        for kind, text, font, height in rows:
            if kind == "rule":
                d.line((x, y + height // 2, xr, y + height // 2), fill=al(th.rule), width=max(1, th.rule_weight))
            elif kind == "field":
                lab_f, val_f = font
                label, value = text.split("\t")
                base = y + round(height / (value.count("\n") + 1) * 0.72)
                draw_spaced_on_baseline(d, (x, base), label, lab_f, al(th.accent_deep), th.caps_tracking)
                for i, line in enumerate(value.split("\n")):
                    d.text((x + round((xr - x) * 0.44), base + i * round(height / (value.count("\n") + 1))), line, font=val_f, fill=al(th.ink), anchor="ls")
            elif kind == "eyebrow":
                draw_spaced(d, (x, y), text, font, al(colour[kind]), th.caps_tracking)
            else:
                d.text((x, y), text, font=font, fill=al(colour[kind]), anchor="lt")
            y += height

    def _draw_bar(self, d: ImageDraw.ImageDraw, bar: tuple[int, int, int, int], span_x: tuple[int, int], ctx: Ctx, al, floor: int) -> None:
        x0, y0, x1, y1 = bar
        th = ctx.theme
        d.rectangle(bar, fill=al(th.ink))
        f = ctx.fonts.load_role("sans_bold", floor)
        draw_spaced(d, (span_x[0], y0 + (y1 - y0 - f.size) // 2), self._follow.upper(), f, al(th.accent), 0.14)
        mid, r = (y0 + y1) // 2, round(floor * 0.4)
        d.polygon([(span_x[1] - 2 * r, mid - r), (span_x[1], mid), (span_x[1] - 2 * r, mid + r)], fill=al(th.accent))
