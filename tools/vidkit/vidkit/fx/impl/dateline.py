"""FX-20: Dateline layer for scene opening time and location (VK-70, PRO-004)."""
from __future__ import annotations

from collections import OrderedDict
import math

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Ctx, ImagePatch, Rect, Span, VidkitError
from vidkit.scene import LayerKind

from ..contracts.card_style import CardStyle
from ..contracts.overlay import Overlay
from .card_styles import PanelCardStyle
from .drawing import draw_spaced, fade, measure_spaced, wrap_text
from .ink_cache import cached_layer

__all__ = ["Dateline"]


class Dateline(Overlay):
    """FX-20: Scene opening dateline locator with location, date and tracking.

    >>> Dateline("VỊNH BẮC BỘ · ĐÊM 2 THÁNG 8, 1964", (0.0, 2.5)).fx_id
    'FX-20'
    """
    fx_id, title = "FX-20", "Dateline"
    kind, source = LayerKind.TEXT, ""

    def __init__(self, text: str, span: Span | tuple[float, float], y: float = 0.12,
                 x: float | None = None, edge: float = 0.4, size: int = 42,
                 align: str = "center", style: CardStyle | None = None) -> None:
        trimmed = text.strip()
        if not trimmed:
            raise VidkitError("dateline text cannot be empty", fix="provide a non-empty text string for dateline")
        if align not in ("center", "left"):
            raise VidkitError(f"dateline align must be 'center' or 'left', got {align!r}", fix="use 'center' or 'left'")
        self._text = trimmed
        self._span = Span.from_value(span)
        self._y = y
        self._x = x
        self._edge = edge
        self._size = size
        self._align = align
        self._style = style if style is not None else PanelCardStyle()
        self._cache: OrderedDict = OrderedDict()

    @property
    def span(self) -> Span:
        return self._span

    @property
    def text(self) -> str:
        return self._text

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    def _layout(self, frame_size: tuple[int, int], ctx: Ctx):
        w, h = frame_size
        k = w / ctx.theme.reference_width
        min_font = 28 if w > h else 40
        fs = max(min_font, round(self._size * k))
        text_upper = self._text.upper()
        pad_side = max(20, round(28 * k))
        room = w - 2 * max(round(ctx.theme.safe_left * k), 8) - 2 * pad_side
        while True:
            font = ctx.fonts.load_role("sans_bold", fs)
            tw = measure_spaced(text_upper, font, ctx.theme.caps_tracking)
            if tw <= room or fs <= min_font:
                break
            fs = max(min_font, fs - 2)
        lines = wrap_text(text_upper, font, room / (1.0 + ctx.theme.caps_tracking)) if tw > room else [text_upper]
        tw = max(measure_spaced(line, font, ctx.theme.caps_tracking) for line in lines)
        th = round(fs * 1.30)

        pad_h = max(20, round(28 * k))
        pad_v = max(12, round(16 * k))
        stripe_w = self._style.stripe_width(k)
        card_w = stripe_w + tw + pad_h * 2
        card_h = th * len(lines) + pad_v * 2

        if self._align == "center":
            cx = w / 2 if self._x is None else self._x * w
            x0 = round(cx - card_w / 2)
        else:
            x0 = round(self._x * w) if self._x is not None else round(ctx.theme.safe_left * k)

        x0 = max(8, min(x0, round(w - card_w - 8)))
        y0 = round(self._y * h)
        box = (x0, y0, x0 + card_w, y0 + card_h)
        return box, font, lines, stripe_w, pad_h, pad_v

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        if self.amount(t) <= 0:
            return None
        return Rect(*self._layout(size, ctx)[0])

    @property
    def static_spans(self) -> tuple[Span, ...]:
        s, e = self._span.start + self._edge, self._span.end - self._edge
        return (Span(s, e),) if s < e else ()

    def clear_cache(self) -> None:
        self._cache.clear()

    def _paint_patch(self, frame_size: tuple[int, int], ctx: Ctx, amount: float) -> ImagePatch:
        w, h = frame_size
        k = w / ctx.theme.reference_width
        box, font, lines, stripe_w, pad_h, pad_v = self._layout(frame_size, ctx)
        x0, y0, x1, y1 = box
        rule_w = max(1, round(ctx.theme.rule_weight * k))
        pad = rule_w + 4
        px0, py0 = max(0, math.floor(x0) - pad), max(0, math.floor(y0) - pad)
        px1, py1 = min(w, math.ceil(x1) + pad), min(h, math.ceil(y1) + pad)
        if px1 <= px0 or py1 <= py0:
            return ImagePatch(Image.new("RGBA", (0, 0)), (0, 0), False, None, frame_size)
        card_layer = Image.new("RGBA", (px1 - px0, py1 - py0), (0, 0, 0, 0))
        d = ImageDraw.Draw(card_layer)
        radius = round(ctx.theme.corner_radius * k)

        fill_col = self._style.fill(ctx.theme)
        out_col = self._style.outline(ctx.theme)
        sbox = (x0 - px0, y0 - py0, x1 - px0, y1 - py0)
        if ctx.theme.panel_opacity > 0.0:
            d.rounded_rectangle(sbox, radius=radius, fill=fill_col + (round(255 * amount * ctx.theme.panel_opacity),),
                                outline=out_col + (round(220 * amount),), width=rule_w)
            if stripe_w > 0:
                d.rectangle((x0 - px0, y0 - py0, x0 + stripe_w - px0, y1 - py0), fill=ctx.theme.accent + (round(255 * amount),))

        tx = x0 + (stripe_w + pad_h if ctx.theme.panel_opacity > 0.0 else pad_h) - px0
        ty = y0 + pad_v - py0
        text_col = self._style.ink(ctx.theme) if ctx.theme.panel_opacity > 0.0 else ctx.theme.text
        for i, line in enumerate(lines):
            ly = ty + i * round(font.size * 1.30)
            if ctx.theme.panel_opacity == 0.0:
                sw = max(1, round(2 * k))
                for dx, dy in ((-sw, 0), (sw, 0), (0, -sw), (0, sw), (-sw, -sw), (sw, -sw), (-sw, sw), (sw, sw)):
                    draw_spaced(d, (tx + dx, ly + dy), line, font, ctx.theme.stroke + (round(255 * amount),), ctx.theme.caps_tracking)
            draw_spaced(d, (tx, ly), line, font, text_col + (round(255 * amount),), ctx.theme.caps_tracking)

        return ImagePatch(card_layer, (px0, py0), False, None, frame_size)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        amount = self.amount(t)
        if amount <= 0:
            return
        if amount >= 1.0:
            patch = cached_layer(self._cache, canvas.size, (ctx.theme, ctx.fonts, ctx.text),
                                 lambda: self._paint_patch(canvas.size, ctx, 1.0), limit=2)
            canvas.composite(patch)
            return
        canvas.composite(self._paint_patch(canvas.size, ctx, amount))
