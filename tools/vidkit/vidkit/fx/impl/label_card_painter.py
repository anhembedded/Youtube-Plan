"""A museum-label paper card with left accent stripe and left-aligned text (VK-69, PRO-003, D-111)."""
from __future__ import annotations

from collections.abc import Sequence

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Ctx, Rect

from ..contracts.card_painter import CardPainter
from ..models.card_line import CardLine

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

    @staticmethod
    def _as_lines(lines: Sequence[str | CardLine]) -> list[CardLine]:
        return [x if isinstance(x, CardLine) else CardLine(str(x)) for x in lines]

    @staticmethod
    def _measure_spaced(text: str, font, tracking: float) -> float:
        space = round(font.size * tracking) if tracking > 0 else 0
        return sum(font.getlength(c) + space for c in text) - space if text else 0.0

    @staticmethod
    def _draw_spaced(d: ImageDraw.ImageDraw, xy: tuple[float, float], text: str, font, fill, tracking: float) -> None:
        x, y = xy
        space = round(font.size * tracking) if tracking > 0 else 0
        for c in text:
            d.text((x, y), c, font=font, fill=fill, anchor="lt")
            x += font.getlength(c) + space

    def _rows(self, frame_size: tuple[int, int], ctx: Ctx, lines: Sequence[str | CardLine], size: int) -> list[tuple]:
        w, h = frame_size
        k = w / ctx.theme.reference_width
        min_font = 28 if w > h else 40
        max_wrap = w * 0.58 if w > h else w * 0.76
        rows = []
        for line in self._as_lines(lines):
            if line.style == "rule":
                rows.append(("rule", "", None, size * k * RULE_GAP * 2, 0.0))
                continue
            role_name, scale = self.ROLE_FONTS[line.style]
            fs = max(min_font, round(size * scale * k))
            font = ctx.fonts.load_role(role_name, fs)
            text_str = line.text.upper() if line.style == "accent" else line.text
            for wrapped_text in ctx.text.wrap(text_str, font, max_wrap, balance=False):
                if line.style == "accent" and ctx.theme.caps_tracking > 0:
                    tw = self._measure_spaced(wrapped_text, font, ctx.theme.caps_tracking)
                else:
                    tw = font.getlength(wrapped_text)
                rows.append((line.style, wrapped_text, font, font.size * 1.30, tw))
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

    def paint(self, canvas: Canvas, ctx: Ctx, lines: Sequence[str | CardLine], progress: float, amount: float, y: float, size: int, pulse: float | None) -> None:
        if amount <= 0:
            return
        w, _ = canvas.size
        k = w / ctx.theme.reference_width
        rows, box, top, stripe_w, pad_h = self._layout(canvas.size, ctx, lines, progress, y, size)
        x0, y0, x1, y1 = box
        alpha = round(255 * amount * ctx.theme.panel_opacity)
        card_layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(card_layer)
        rule_w = max(1, round(ctx.theme.rule_weight * k))
        radius = round(ctx.theme.corner_radius * k)
        d.rounded_rectangle(box, radius=radius, fill=ctx.theme.paper + (alpha,), outline=ctx.theme.rule + (round(220 * amount),), width=rule_w)
        d.rectangle((x0, y0, x0 + stripe_w, y1), fill=ctx.theme.accent + (round(255 * amount),))
        cur_y = top
        tx = x0 + stripe_w + pad_h
        for role, text, font, row_h, _ in rows:
            if role == "rule":
                ry = round(cur_y + row_h / 2)
                d.line((tx, ry, x1 - pad_h, ry), fill=ctx.theme.rule + (round(180 * amount),), width=rule_w)
            elif role == "accent":
                self._draw_spaced(d, (tx, cur_y), text, font, ctx.theme.accent_deep + (round(255 * amount),), ctx.theme.caps_tracking)
            else:
                d.text((tx, cur_y), text, font=font, fill=ctx.theme.ink + (round(255 * amount),), anchor="lt")
            cur_y += row_h
        canvas.composite(card_layer)
