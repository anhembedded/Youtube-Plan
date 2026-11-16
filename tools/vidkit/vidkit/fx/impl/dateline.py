"""FX-20: Dateline layer for scene opening time and location (VK-70, PRO-004)."""
from __future__ import annotations

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Ctx, Rect, VidkitError

from ..contracts.ink_layer import InkLayer
from ..contracts.overlay import Overlay
from .drawing import draw_spaced, fade, measure_spaced, wrap_text

__all__ = ["Dateline"]


class Dateline(InkLayer, Overlay):
    """FX-20: Scene opening dateline locator with location, date and tracking.

    >>> Dateline("VỊNH BẮC BỘ · ĐÊM 2 THÁNG 8, 1964", (0.0, 2.5)).fx_id
    'FX-20'
    """
    fx_id, title = "FX-20", "Dateline"
    kind, source = "text", ""

    def __init__(self, text: str, span: tuple[float, float], y: float = 0.12,
                 x: float | None = None, edge: float = 0.4, size: int = 42,
                 align: str = "center") -> None:
        super().__init__()
        trimmed = text.strip()
        if not trimmed:
            raise VidkitError("dateline text cannot be empty", fix="provide a non-empty text string for dateline")
        if align not in ("center", "left"):
            raise VidkitError(f"dateline align must be 'center' or 'left', got {align!r}", fix="use 'center' or 'left'")
        self._text = trimmed
        self._span = span
        self._y = y
        self._x = x
        self._edge = edge
        self._size = size
        self._align = align

    @property
    def span(self) -> tuple[float, float]:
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
        stripe_w = max(4, round(5 * k)) if ctx.theme.card_style == "label" else 0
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

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        amount = self.amount(t)
        if amount <= 0:
            return
        size = canvas.size
        self._show(canvas, self._ink(("card", amount), size, ctx, lambda: self._paint(size, ctx, amount)))

    def _paint(self, size: tuple[int, int], ctx: Ctx, amount: float) -> Image.Image:
        """The whole card at the fade amount `amount`, drawn on a transparent frame; the base crops it and reuses it (EPIC-014)."""
        w, _ = size
        k = w / ctx.theme.reference_width
        box, font, lines, stripe_w, pad_h, pad_v = self._layout(size, ctx)
        x0, y0, x1, y1 = box

        card_layer = Image.new("RGBA", size, (0, 0, 0, 0))
        d = ImageDraw.Draw(card_layer)
        rule_w = max(1, round(ctx.theme.rule_weight * k))
        radius = round(ctx.theme.corner_radius * k)
        is_label = ctx.theme.card_style == "label"

        fill_col = ctx.theme.paper if is_label else ctx.theme.background
        out_col = ctx.theme.rule if is_label else ctx.theme.stroke
        d.rounded_rectangle(box, radius=radius, fill=fill_col + (round(255 * amount * ctx.theme.panel_opacity),),
                            outline=out_col + (round(220 * amount),), width=rule_w)

        if is_label and stripe_w > 0:
            d.rectangle((x0, y0, x0 + stripe_w, y1), fill=ctx.theme.accent + (round(255 * amount),))

        tx = x0 + stripe_w + pad_h
        ty = y0 + pad_v
        text_col = ctx.theme.ink if is_label else ctx.theme.text
        for i, line in enumerate(lines):
            draw_spaced(d, (tx, ty + i * round(font.size * 1.30)), line, font, text_col + (round(255 * amount),), ctx.theme.caps_tracking)

        return card_layer
