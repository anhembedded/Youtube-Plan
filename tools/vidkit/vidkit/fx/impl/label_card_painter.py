"""A museum-label paper card with left accent stripe and left-aligned text (VK-69, PRO-003, D-111)."""
from __future__ import annotations

from collections import OrderedDict
from collections.abc import Sequence
import math

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Ctx, ImagePatch, Rect

from ..contracts.card_painter import CardPainter
from ..models.card_line import CardLine
from .card_runs import row_runs
from .drawing import draw_spaced, measure_spaced
from .ink_cache import cached_layer

__all__ = ["LabelCardPainter"]

RULE_GAP = 0.35


class LabelCardPainter(CardPainter):
    """Museum-label paper card with left accent stripe and left-aligned text (VK-69, PRO-003, D-111).

    >>> LabelCardPainter().paint.__name__
    'paint'
    """

    ROLE_FONTS = {
        "title": ("serif_semibold", 1.15),
        "strong": ("serif_semibold", 1.0),
        "body": ("serif", 0.88),
        "accent": ("sans_bold", 0.75),
    }

    def __init__(self) -> None:
        self._cache: OrderedDict = OrderedDict()

    def clear_cache(self) -> None:
        self._cache.clear()

    @staticmethod
    def _as_lines(lines: Sequence[str | CardLine]) -> list[CardLine]:
        return [x if isinstance(x, CardLine) else CardLine(str(x)) for x in lines]

    @staticmethod
    def _measure_spaced(text: str, font, tracking: float) -> float:
        return measure_spaced(text, font, tracking)

    @staticmethod
    def _draw_spaced(d: ImageDraw.ImageDraw, xy: tuple[float, float], text: str, font, fill, tracking: float) -> None:
        draw_spaced(d, xy, text, font, fill, tracking)

    @staticmethod
    def _dim(colour: tuple[int, int, int], ctx: Ctx, opacity: float) -> tuple[int, int, int]:
        """`colour` faded toward the paper by `1 - opacity`: text drawn into the card layer replaces its pixels, so a dim line is a paler colour, not a translucent one."""
        return tuple(round(p + (c - p) * opacity) for c, p in zip(colour, ctx.theme.paper))

    def _rows(self, frame_size: tuple[int, int], ctx: Ctx, lines: Sequence[str | CardLine], size: int) -> list[tuple]:
        w, h = frame_size
        k = w / ctx.theme.reference_width
        min_font = 28 if w > h else 40
        max_wrap = w * 0.58 if w > h else w * 0.76
        rows = []
        for line in self._as_lines(lines):
            if line.style == "rule":
                rows.append(("rule", "", None, size * k * RULE_GAP * 2, 0.0, 1.0, ()))
                continue
            role_name, scale = self.ROLE_FONTS[line.style]
            fs = max(min_font, round(size * scale * k))
            font = ctx.fonts.load_role(role_name, fs)
            text_str = line.text.upper() if line.style == "accent" else line.text
            wrapped = ctx.text.wrap(text_str, font, max_wrap, balance=False)
            runs = row_runs(text_str, wrapped, () if line.style == "accent" else line.marks)
            for wrapped_text, run in zip(wrapped, runs):
                if line.style == "accent" and ctx.theme.caps_tracking > 0:
                    tw = self._measure_spaced(wrapped_text, font, ctx.theme.caps_tracking)
                else:
                    tw = font.getlength(wrapped_text)
                rows.append((line.style, wrapped_text, font, font.size * 1.30, tw, line.opacity, run))
        return rows

    def _layout(self, frame_size: tuple[int, int], ctx: Ctx, lines: Sequence[str | CardLine], progress: float, y: float, size: int):
        w, h = frame_size
        k = w / ctx.theme.reference_width
        rows = self._rows(frame_size, ctx, lines, size)
        tw = max((r[4] for r in rows), default=0.0)
        th = sum(r[3] for r in rows)
        pad_h = max(24, round(36 * k))
        pad_v = max(20, round(26 * k))
        stripe_w = max(4, round(6 * k))
        card_w = stripe_w + pad_h * 2 + tw
        card_h = pad_v * 2 + th
        cx, cy = w / 2, h * y
        x0, y0 = round(cx - card_w / 2), round(cy - card_h / 2)
        box = (x0, y0, x0 + card_w, y0 + card_h)
        return rows, box, y0 + pad_v, stripe_w, pad_h

    def box(self, frame_size: tuple[int, int], ctx: Ctx, lines: Sequence[str | CardLine], progress: float, y: float, size: int) -> Rect:
        return Rect(*self._layout(frame_size, ctx, lines, progress, y, size)[1])

    def _draw_patch(self, frame_size: tuple[int, int], ctx: Ctx, lines: Sequence[str | CardLine], progress: float, amount: float, y: float, size: int) -> ImagePatch:
        w, h = frame_size
        k = w / ctx.theme.reference_width
        rows, box, top, stripe_w, pad_h = self._layout(frame_size, ctx, lines, progress, y, size)
        x0, y0, x1, y1 = box
        rule_w = max(1, round(ctx.theme.rule_weight * k))
        pad = rule_w + 4
        px0, py0 = max(0, math.floor(x0) - pad), max(0, math.floor(y0) - pad)
        px1, py1 = min(w, math.ceil(x1) + pad), min(h, math.ceil(y1) + pad)
        if px1 <= px0 or py1 <= py0:
            return ImagePatch(Image.new("RGBA", (0, 0)), (0, 0), False, None, frame_size)
        alpha = round(255 * amount * ctx.theme.panel_opacity)
        card_layer = Image.new("RGBA", (px1 - px0, py1 - py0), (0, 0, 0, 0))
        d = ImageDraw.Draw(card_layer)
        radius = round(ctx.theme.corner_radius * k)
        sbox = (x0 - px0, y0 - py0, x1 - px0, y1 - py0)
        if ctx.theme.panel_opacity > 0.0:
            d.rounded_rectangle(sbox, radius=radius, fill=ctx.theme.paper + (alpha,), outline=ctx.theme.rule + (round(220 * amount),), width=rule_w)
            d.rectangle((x0 - px0, y0 - py0, x0 + stripe_w - px0, y1 - py0), fill=ctx.theme.accent + (round(255 * amount),))
        cur_y = top - py0
        tx = x0 + stripe_w + pad_h - px0
        stroke_kw = {} if ctx.theme.panel_opacity > 0.0 else {"stroke_width": max(1, round(2 * k)), "stroke_fill": ctx.theme.stroke + (round(255 * amount),)}
        base_ink = ctx.theme.text if ctx.theme.panel_opacity == 0.0 else ctx.theme.ink
        for role, text, font, row_h, _, opacity, runs in rows:
            if role == "rule":
                if ctx.theme.panel_opacity > 0.0:
                    ry = round(cur_y + row_h / 2)
                    d.line((tx, ry, x1 - pad_h - px0, ry), fill=ctx.theme.rule + (round(180 * amount),), width=rule_w)
            elif role == "accent":
                accent_col = ctx.theme.accent if ctx.theme.panel_opacity == 0.0 else ctx.theme.accent_deep
                self._draw_spaced(d, (tx, cur_y), text, font, self._dim(accent_col, ctx, opacity) + (round(255 * amount),), ctx.theme.caps_tracking)
            elif runs:
                for s, e, hot in runs:
                    colour = (ctx.theme.accent if ctx.theme.panel_opacity == 0.0 else ctx.theme.accent_deep) if hot else self._dim(base_ink, ctx, opacity)
                    d.text((tx + font.getlength(text[:s]), cur_y), text[s:e], font=font, fill=colour + (round(255 * amount),), anchor="lt", **stroke_kw)
            else:
                d.text((tx, cur_y), text, font=font, fill=self._dim(base_ink, ctx, opacity) + (round(255 * amount),), anchor="lt", **stroke_kw)
            cur_y += row_h
        return ImagePatch(card_layer, (px0, py0), False, None, frame_size)

    def paint(self, canvas: Canvas, ctx: Ctx, lines: Sequence[str | CardLine], progress: float, amount: float, y: float, size: int, pulse: float | None) -> None:
        if amount <= 0:
            return
        if amount >= 1.0:
            key = (canvas.size, tuple(self._as_lines(lines)), y, size)
            patch = cached_layer(self._cache, key, (ctx.theme, ctx.fonts, ctx.text),
                                 lambda: self._draw_patch(canvas.size, ctx, lines, progress, 1.0, y, size), limit=8)
            canvas.composite(patch)
            return
        canvas.composite(self._draw_patch(canvas.size, ctx, lines, progress, amount, y, size))
