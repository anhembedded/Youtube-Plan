"""FX-22: the object caption: a short label at the top left that says what the object is and where it is (VK-74, D-121, D-123, PRO-026)."""
from __future__ import annotations

from collections import OrderedDict
from collections.abc import Sequence
import math

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Colour, Ctx, ImagePatch, Rect, Span, VidkitError
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from .drawing import ease, fade, wrap_text
from .ink_cache import cached_layer
from .literary_style import corner_scrim_patch, draw_hairline, place_patch, render_tracked_text, tracked_text_pad

__all__ = ["ObjectCaption"]

_STYLES = ("default", "literary")


class ObjectCaption(Overlay):
    """FX-22: a short gold rule, the object's name in the serif face and under it one or more lines in the sans face (D-121),
    or in `style="literary"` (PRO-026) a small wide-tracked serif eyebrow, thin muted hairline, and large italic serif theme line
    over a soft corner scrim with no hard outline.

    >>> ObjectCaption("Nam tuần đồ", (0.0, 4.0)).fx_id
    'FX-22'
    """
    fx_id, title = "FX-22", "Object caption"
    kind, source = LayerKind.TEXT, ""

    def __init__(self, name: str, span: Span | tuple[float, float], lines: Sequence[str] = (), edge: float | None = None, top: float | None = None,
                 at: tuple[float, float] | None = None, align: str = "left", size: int | None = None,
                 style: str = "default", tracking: float | None = None, accent: Colour | None = None,
                 text_colour: Colour | None = None, rule_opacity: float = 0.55, scrim: float = 0.72,
                 drift_px: float | None = None) -> None:
        if not name.strip():
            raise VidkitError("the object caption has no name", fix="give the object's name as `name`")
        resolved_top = (0.72 if style == "literary" else 0.105) if top is None else float(top)
        if not 0.02 <= resolved_top <= 0.9:
            raise VidkitError(f"the object caption `top` is {resolved_top}", fix="use a share of the frame height between 0.02 and 0.9")
        if at is not None and not (len(at) == 2 and all(0.0 <= v <= 1.0 for v in at)):
            raise VidkitError(f"the object caption `at` is {at!r}", fix="write two fractions [x, y] of the frame width and height, each from 0 to 1")
        if align not in ("left", "right", "center"):
            raise VidkitError(f"the object caption `align` is {align!r}", fix='write "left", "right" or "center"')
        if size is not None and size < 20:
            raise VidkitError(f"the object caption `size` is {size}", fix="write a size of at least 20 reference pixels, or leave it out")
        if style not in _STYLES:
            raise VidkitError(f"the object caption `style` is {style!r}", fix=f"use one of: {', '.join(_STYLES)}")
        if not 0.0 <= rule_opacity <= 1.0:
            raise VidkitError(f"the object caption `rule_opacity` is {rule_opacity}", fix="use a value between 0 and 1")
        if not 0.0 <= scrim <= 1.0:
            raise VidkitError(f"the object caption `scrim` is {scrim}", fix="use a value between 0 and 1")
        self._at, self._align, self._size = at, align, size
        self._style = style
        self._tracking = 0.24 if tracking is None else float(tracking)
        self._accent = tuple(accent) if accent is not None else None
        self._text_colour = tuple(text_colour) if text_colour is not None else None
        self._rule_opacity = float(rule_opacity)
        self._scrim = float(scrim)
        self._drift_px = (6.0 if style == "literary" else 0.0) if drift_px is None else float(drift_px)
        self._cache: OrderedDict = OrderedDict()
        self._scrim_cache: OrderedDict = OrderedDict()
        self._name = name.strip()
        self._span = Span.from_value(span)
        self._lines = tuple(str(x).strip() for x in lines if str(x).strip())
        self._edge = (0.85 if style == "literary" else 0.4) if edge is None else float(edge)
        self._top = resolved_top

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

    def _scrim_layer(self, size: tuple[int, int]) -> Image.Image:
        return cached_layer(self._scrim_cache, size, ("literary_scrim", self._scrim), lambda: corner_scrim_patch(size, strength=self._scrim), 2)

    def _draw_literary(self, frame: tuple[int, int], ctx: Ctx) -> Image.Image:
        """PRO-026 1930s literary style: small wide-tracked serif eyebrow, thin muted hairline, large italic serif quote."""
        w, h = frame
        k = w / ctx.theme.reference_width
        th = ctx.theme
        accent = self._accent if self._accent is not None else th.accent
        colour = self._text_colour if self._text_colour is not None else th.text
        quote_px = max(20, round((self._size if self._size is not None else 31) * k))
        eye_px = max(12, round(quote_px * 0.55))
        f_eye = ctx.fonts.load_role("serif", eye_px)
        f_quote = ctx.fonts.load_role("serif_italic", quote_px)
        max_room = round(w * 0.44)
        wrapped = [ln for raw in self._lines for ln in wrap_text(raw, f_quote, max_room)]
        shadow = 6.0 * k
        off_eye = (0, max(1, round(k)))
        off_q = (0, max(1, round(1.5 * k)))
        eye_patch = render_tracked_text(self._name, f_eye, self._tracking, colour, alpha=0.92, soft_shadow=shadow * 0.8, shadow_alpha=0.45, shadow_offset=off_eye)
        quote_patches = [render_tracked_text(ln, f_quote, 0.0, colour, alpha=0.98, soft_shadow=shadow, shadow_alpha=0.55, shadow_offset=off_q) for ln in wrapped]
        pad_eye = tracked_text_pad(shadow * 0.8, off_eye)
        pad_q = tracked_text_pad(shadow, off_q)
        ax = self._at[0] * w if self._at is not None else round(0.052 * w)
        ay = self._at[1] * h if self._at is not None else round(self._top * h)
        layer = Image.new("RGBA", frame, (0, 0, 0, 0))
        x_draw = min(max(ax, 0.03 * w), w * 0.55)
        place_patch(layer, eye_patch, (x_draw - pad_eye, ay - pad_eye), "lt", 1.0)
        rule_y = ay + eye_px + round(10 * k)
        rule_w = max(40, round(74 * k))
        draw_hairline(layer, x_draw, rule_y, rule_w, max(1.0, 0.9 * k), accent, self._rule_opacity)
        qy = rule_y + round(18 * k)
        for qp in quote_patches:
            place_patch(layer, qp, (x_draw - pad_q, qy - pad_q), "lt", 1.0)
            qy += round(quote_px * 1.28)
        return layer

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
        if self._style == "literary":
            return self._draw_literary(size, ctx)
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
        d.rectangle((bar[0] - stroke, bar[1] - stroke, bar[2] + stroke, bar[3] + stroke), fill=th.stroke + (255,))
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
        if a <= 0:
            return
        if self._style == "literary" and self._scrim > 0:
            canvas.composite(self._scrim_layer(canvas.size), a)
        dy = 0
        if self._style == "literary" and self._drift_px > 0 and self._edge > 0:
            k = canvas.size[0] / ctx.theme.reference_width
            progress = ease(min(1.0, max(0.0, (t - self._span.start) / self._edge)))
            dy = round((1.0 - progress) * self._drift_px * k)
        ink = self._ink(canvas.size, ctx)
        if dy != 0 and isinstance(ink, ImagePatch):
            shifted = ImagePatch(ink.image, (ink.position[0], ink.position[1] + dy), ink.opaque, ink.ink_bounds, ink.full_size)
            canvas.composite(shifted, a)
        else:
            canvas.composite(ink, a)

    def clear_cache(self) -> None:
        """Clears transient caption ink cache (PRB-5, EPIC-016F)."""
        self._cache.clear()
        self._scrim_cache.clear()
