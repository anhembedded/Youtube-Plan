"""FX-15 ruler timeline with ticks, tiered event labels, breaks, dimensions and silence hatching (VK-71, PRO-003, D-111)."""
from __future__ import annotations

from collections import OrderedDict
from collections.abc import Sequence

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Ctx, Rect, Span, VidkitError
from vidkit.scene import Layer, LayerKind

from .drawing import draw_spaced, fade, measure_spaced
from .ink_cache import cached_layer

__all__ = ["RulerTimeline"]


def _norm_event(e: dict | tuple) -> dict:
    if isinstance(e, tuple):
        yr = e[0]
        lab = e[1] if len(e) > 1 else ""
        note = e[2] if len(e) > 2 else ""
        lvl = e[3] if len(e) > 3 else 0
        side = e[4] if len(e) > 4 else "left"
        return {"year": yr, "label": str(lab), "note": str(note), "level": int(lvl), "side": str(side)}
    return {
        "year": e.get("year", 0),
        "label": str(e.get("label", "")),
        "note": str(e.get("note", "")),
        "level": int(e.get("level", 0)),
        "side": str(e.get("side", "left")),
    }


def _norm_span_item(item: dict | tuple) -> dict:
    if isinstance(item, tuple):
        return {"start": item[0], "end": item[1], "label": str(item[2]) if len(item) > 2 else ""}
    return {"start": item.get("start", 0), "end": item.get("end", 0), "label": str(item.get("label", ""))}


def _norm_break(b: dict | tuple | None) -> dict | None:
    if b is None:
        return None
    if isinstance(b, tuple):
        return {"after": b[0], "resume": b[1]}
    return {"after": b.get("after", 0), "resume": b.get("resume", 0)}


class RulerTimeline(Layer):
    """FX-15: A horizontal ruler timeline with ticks, scale breaks, dimension lines, and tiered event markers.

    >>> RulerTimeline((0.0, 4.0), 1680, 1780, title="Cuộn ba").kind.value
    'text'
    """
    kind, source = LayerKind.TEXT, ""

    def __init__(self,
                 span: Span | tuple[float, float],
                 start_year: float,
                 end_year: float,
                 title: str = "",
                 fig: str = "",
                 subtitle: str = "",
                 footer: str = "",
                 events: Sequence[dict | tuple] = (),
                 dimensions: Sequence[dict | tuple] = (),
                 silences: Sequence[dict | tuple] = (),
                 scale_break: dict | tuple | None = None,
                 major_step: float = 20.0,
                 minor_step: float = 5.0,
                 edge: float = 0.4,
                 y: float = 0.60) -> None:
        if end_year <= start_year:
            raise VidkitError(f"end_year ({end_year}) must be greater than start_year ({start_year})", fix="provide end_year > start_year")
        self._span = Span.from_value(span)
        self._start_year = float(start_year)
        self._end_year = float(end_year)
        self._title = title.strip()
        self._fig = fig.strip()
        self._subtitle = subtitle.strip()
        self._footer = footer.strip()
        self._events = tuple(_norm_event(e) for e in events)
        self._dimensions = tuple(_norm_span_item(d) for d in dimensions)
        self._silences = tuple(_norm_span_item(s) for s in silences)
        self._break = _norm_break(scale_break)
        self._major_step = float(major_step)
        self._minor_step = float(minor_step)
        self._edge = edge
        self._y = y
        self._cache: OrderedDict = OrderedDict()

    @property
    def span(self) -> Span:
        return self._span

    @property
    def text(self) -> str:
        parts = [self._fig, self._title, self._subtitle]
        parts.extend(f"{e['label']} {e['note']}".strip() for e in self._events)
        parts.extend(d["label"] for d in self._dimensions)
        parts.extend(s["label"] for s in self._silences)
        return " ".join(p for p in parts if p)

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        if self.amount(t) <= 0:
            return None
        w, h = size
        return Rect(round(w * 0.05), round(h * 0.15), round(w * 0.95), round(h * 0.88))

    def _year_to_x(self, year: float, xa: float, xb: float, k: float) -> float:
        if self._break is not None and year > self._break["after"]:
            return xb - max(20, round(60 * k))
        break_yr = self._break["after"] if self._break is not None else self._end_year
        frac = (year - self._start_year) / (break_yr - self._start_year) if break_yr > self._start_year else 0.0
        ruler_w = (xb - xa) * 0.82 if self._break is not None else (xb - xa)
        return xa + frac * ruler_w

    def _draw_header(self, d: ImageDraw.ImageDraw, ctx: Ctx, size: tuple[int, int], x: float, y: float, k: float, a: float) -> None:
        w, h = size
        if self._fig:
            fig_f = ctx.fonts.load_role("sans_bold", max(16, round(20 * k)))
            draw_spaced(d, (x, y), self._fig.upper(), fig_f, ctx.theme.accent_deep + (round(255 * a),), ctx.theme.caps_tracking)
            y += max(20, round(26 * k))
        if self._title:
            min_f = 40 if h > w else 28
            title_f = ctx.fonts.load_role("serif_semibold", max(min_f, round(38 * k)))
            d.text((x, y), self._title, font=title_f, fill=ctx.theme.ink + (round(255 * a),), anchor="lt")
            y += round(title_f.size * 1.35)
        if self._subtitle:
            sub_f = ctx.fonts.load_role("serif", max(18, round(22 * k)))
            d.text((x, y), self._subtitle, font=sub_f, fill=ctx.theme.rule + (round(255 * a),), anchor="lt")

    def _draw_ruler_bar(self, d: ImageDraw.ImageDraw, ctx: Ctx, xa: float, xb: float, ry: float, k: float, a: float) -> None:
        rh = max(16, round(24 * k))
        rw = max(1, round(ctx.theme.rule_weight * k))
        main_xb = self._year_to_x(self._break["after"], xa, xb, k) if self._break is not None else xb
        d.rectangle((xa, ry, main_xb, ry + rh), fill=ctx.theme.paper + (round(255 * a),), outline=ctx.theme.ink + (round(255 * a),), width=rw)
        sans_f = ctx.fonts.load_role("sans", max(14, round(18 * k)))
        cur = self._start_year
        limit = self._break["after"] if self._break is not None else self._end_year
        while cur <= limit + 0.01:
            tx = self._year_to_x(cur, xa, xb, k)
            is_major = abs(cur % self._major_step) < 0.01
            tall = max(16, round(24 * k)) if is_major else max(8, round(12 * k))
            d.line((tx, ry + rh, tx, ry + rh + tall), fill=ctx.theme.ink + (round(255 * a),), width=rw)
            if is_major:
                draw_spaced(d, (tx - max(16, round(20 * k)), ry + rh + tall + max(4, round(6 * k))), str(round(cur)), sans_f,
                            ctx.theme.rule + (round(255 * a),), 0.0)
            cur += self._minor_step
        if self._break is not None:
            bx = main_xb + max(10, round(16 * k))
            for dx in (-max(4, round(5 * k)), max(4, round(5 * k))):
                d.line((bx + dx - max(4, round(5 * k)), ry - 4, bx + dx + max(4, round(5 * k)), ry + rh + 4),
                       fill=ctx.theme.ink + (round(255 * a),), width=rw)
            resumed_xa = bx + max(16, round(24 * k))
            d.rectangle((resumed_xa, ry, xb, ry + rh), fill=ctx.theme.paper + (round(255 * a),), outline=ctx.theme.ink + (round(255 * a),), width=rw)

    def _draw_events(self, d: ImageDraw.ImageDraw, ctx: Ctx, xa: float, xb: float, ry: float, k: float, a: float) -> None:
        rw = max(1, round(ctx.theme.rule_weight * k))
        lab_f = ctx.fonts.load_role("sans_bold", max(16, round(20 * k)))
        note_f = ctx.fonts.load_role("serif", max(16, round(20 * k)))
        for ev in self._events:
            yr = ev["year"]
            side = ev["side"]
            if isinstance(yr, (list, tuple)):
                x1, x2 = self._year_to_x(yr[0], xa, xb, k), self._year_to_x(yr[1], xa, xb, k)
                d.rectangle((x1, ry - max(14, round(20 * k)), x2, ry - 4), fill=ctx.theme.accent + (round(255 * a),),
                            outline=ctx.theme.ink + (round(255 * a),), width=rw)
                x = (x1 + x2) / 2
            else:
                x = self._year_to_x(float(yr), xa, xb, k)
                r = max(6, round(8 * k))
                d.ellipse((x - r, ry - r, x + r, ry + r), fill=ctx.theme.accent + (round(255 * a),),
                          outline=ctx.theme.ink + (round(255 * a),), width=rw)
            top = ry - max(50, round(70 * k)) - ev["level"] * max(50, round(68 * k))
            d.line((x, ry - max(8, round(10 * k)), x, top), fill=ctx.theme.ink + (round(255 * a),), width=rw)
            dx = -max(12, round(16 * k)) if side in ("right", "r") else max(12, round(16 * k))
            ex = x + dx if side not in ("right", "r") else x + dx - measure_spaced(ev["label"].upper(), lab_f, ctx.theme.caps_tracking)
            draw_spaced(d, (ex, top - max(6, round(8 * k))), ev["label"].upper(), lab_f, ctx.theme.ink + (round(255 * a),), ctx.theme.caps_tracking)
            if ev["note"]:
                nx = x + dx if side not in ("right", "r") else x + dx - note_f.getlength(ev["note"])
                nx = max(xa, min(nx, xb - note_f.getlength(ev["note"])))
                d.text((nx, top + max(16, round(22 * k))), ev["note"], font=note_f, fill=ctx.theme.ink + (round(255 * a),), anchor="lt")

    def _draw_dimensions(self, d: ImageDraw.ImageDraw, ctx: Ctx, xa: float, xb: float, ry: float, k: float, a: float) -> None:
        rw = max(1, round(ctx.theme.rule_weight * k))
        dy = ry + max(70, round(96 * k))
        dim_f = ctx.fonts.load_role("serif_italic", max(18, round(24 * k)))
        for dim in self._dimensions:
            x1, x2 = self._year_to_x(dim["start"], xa, xb, k), self._year_to_x(dim["end"], xa, xb, k)
            d.line((x1, dy, x2, dy), fill=ctx.theme.ink + (round(255 * a),), width=rw)
            arr = max(8, round(12 * k))
            d.polygon([(x1, dy), (x1 + arr, dy - arr / 2), (x1 + arr, dy + arr / 2)], fill=ctx.theme.ink + (round(255 * a),))
            d.polygon([(x2, dy), (x2 - arr, dy - arr / 2), (x2 - arr, dy + arr / 2)], fill=ctx.theme.ink + (round(255 * a),))
            tw = dim_f.getlength(dim["label"])
            d.text(((x1 + x2 - tw) / 2, dy + max(8, round(12 * k))), dim["label"], font=dim_f, fill=ctx.theme.ink + (round(255 * a),), anchor="lt")

    def _draw_silences(self, d: ImageDraw.ImageDraw, ctx: Ctx, xa: float, xb: float, ry: float, k: float, a: float) -> None:
        rw = max(1, round(ctx.theme.rule_weight * k))
        sy = ry + max(76, round(104 * k))
        sil_f = ctx.fonts.load_role("serif_italic", max(18, round(24 * k)))
        for sil in self._silences:
            x1, x2 = self._year_to_x(sil["start"], xa, xb, k), self._year_to_x(sil["end"], xa, xb, k)
            d.line((x1, sy, x2, sy), fill=ctx.theme.ink + (round(255 * a),), width=rw)
            d.line((x1, sy - max(6, round(8 * k)), x1, sy), fill=ctx.theme.ink + (round(255 * a),), width=rw)
            d.line((x2, sy - max(6, round(8 * k)), x2, sy), fill=ctx.theme.ink + (round(255 * a),), width=rw)
            hatch_step = max(8, round(10 * k))
            cur = round(x1) + 4
            while cur < round(x2) - 4:
                d.line((cur, sy + max(4, round(6 * k)), cur + max(6, round(8 * k)), sy + max(10, round(14 * k))),
                       fill=ctx.theme.rule + (round(255 * a),), width=1)
                cur += hatch_step
            tw = sil_f.getlength(sil["label"])
            d.text(((x1 + x2 - tw) / 2, sy + max(18, round(24 * k))), sil["label"], font=sil_f, fill=ctx.theme.ink + (round(255 * a),), anchor="lt")

    def _caption_rects(self, ctx: Ctx, xa: float, xb: float, ry: float, k: float) -> list[tuple[float, float, float, float]]:
        """The boxes (x0, y0, x1, y1) of the captions under the silences and of the labels of the dimension lines: what the footer must keep clear of."""
        rects = []
        sil_f = ctx.fonts.load_role("serif_italic", max(18, round(24 * k)))
        for sil in self._silences:
            x1, x2 = self._year_to_x(sil["start"], xa, xb, k), self._year_to_x(sil["end"], xa, xb, k)
            tw, top = sil_f.getlength(sil["label"]), ry + max(76, round(104 * k)) + max(18, round(24 * k))
            rects.append(((x1 + x2 - tw) / 2, top, (x1 + x2 + tw) / 2, top + sil_f.size * 1.3))
        dim_f = ctx.fonts.load_role("serif_italic", max(18, round(24 * k)))
        for dim in self._dimensions:
            x1, x2 = self._year_to_x(dim["start"], xa, xb, k), self._year_to_x(dim["end"], xa, xb, k)
            tw, top = dim_f.getlength(dim["label"]), ry + max(70, round(96 * k)) + max(8, round(12 * k))
            rects.append(((x1 + x2 - tw) / 2, top, (x1 + x2 + tw) / 2, top + dim_f.size * 1.3))
        return rects

    def _draw_footer(self, d: ImageDraw.ImageDraw, ctx: Ctx, size: tuple[int, int], ruler: tuple[float, float, float], k: float, a: float) -> None:
        """The channel name at the bottom of the plate: at the right edge, or at the left edge when a caption would lie on it (the first free place wins)."""
        if not self._footer:
            return
        w, h = size
        xa, xb, ry = ruler
        foot_f = ctx.fonts.load_role("sans_bold", max(14, round(16 * k)))
        text = self._footer.upper()
        fw, y = measure_spaced(text, foot_f, 0.15), round(h * 0.83)
        taken = self._caption_rects(ctx, xa, xb, ry, k)
        gap = max(8, round(12 * k))
        for x in (xb - fw, xa):
            if not any(x - gap < r[2] and r[0] < x + fw + gap and y - gap < r[3] and r[1] < y + foot_f.size + gap for r in taken):
                break
        draw_spaced(d, (x, y), text, foot_f, ctx.theme.rule + (round(255 * a),), 0.15)

    @property
    def static_spans(self) -> tuple[Span, ...]:
        s, e = self._span.start + self._edge, self._span.end - self._edge
        return (Span(s, e),) if s < e else ()

    def clear_cache(self) -> None:
        self._cache.clear()

    def _paint_layer(self, size: tuple[int, int], ctx: Ctx, a: float) -> Image.Image:
        w, h = size
        k = w / ctx.theme.reference_width
        layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        plate_box = (round(w * 0.06), round(h * 0.16), round(w * 0.94), round(h * 0.86))
        rw = max(1, round(ctx.theme.rule_weight * k))
        d.rounded_rectangle(plate_box, radius=round(ctx.theme.corner_radius * k),
                            fill=ctx.theme.paper + (round(255 * a * ctx.theme.panel_opacity),),
                            outline=ctx.theme.rule + (round(220 * a),), width=rw)
        xa, xb = round(w * 0.09), round(w * 0.91)
        ry = round(h * self._y)
        self._draw_header(d, ctx, (w, h), xa, round(h * 0.20), k, a)
        self._draw_ruler_bar(d, ctx, xa, xb, ry, k, a)
        self._draw_events(d, ctx, xa, xb, ry, k, a)
        self._draw_dimensions(d, ctx, xa, xb, ry, k, a)
        self._draw_silences(d, ctx, xa, xb, ry, k, a)
        self._draw_footer(d, ctx, (w, h), (xa, xb, ry), k, a)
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
