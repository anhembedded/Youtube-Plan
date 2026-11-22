"""Zero-box floating editorial card painter: radial scrim, top bronze hairline, left-aligned serif title."""
from __future__ import annotations

from collections.abc import Sequence

from PIL import Image

from vidkit.core import Canvas, Ctx, ImagePatch, Rect, TextStyle

from ..models.card_line import CardLine
from .card_runs import row_runs
from .drawing import ease
from .panel_card_painter import PanelCardPainter, RULE_GAP

__all__ = ["EditorialCardPainter"]


class EditorialCardPainter(PanelCardPainter):
    """Floating documentary HUD without rounded boxes or borders: soft radial dark scrim, crisp top accent rule, and left-aligned typography.

    >>> EditorialCardPainter().slide_seconds
    0.35
    """

    def __init__(self, slide: float = 0.35) -> None:
        super().__init__(slide=slide)

    @property
    def supports_pulse(self) -> bool:
        return False

    def _rows(self, frame_size: tuple[int, int], ctx: Ctx, lines: Sequence[str | CardLine], size: int) -> list[tuple]:
        w = frame_size[0]
        k = w / ctx.theme.reference_width
        rows = []
        for line in self._as_lines(lines):
            if line.style == "rule":
                rows.append(("rule", "", None, size * k * RULE_GAP * 1.4, 0.0, 1.0, ()))
                continue
            scale, bold, _ = self.ROLES[line.style]
            px = max(8, round(size * scale * k))
            font = ctx.fonts.load_role("serif_semibold", px) if line.style == "title" else ctx.fonts.load(px, bold=bold)
            wrapped = ctx.text.wrap(line.text, font, w * 0.84, balance=False)
            runs = row_runs(line.text, wrapped, line.marks)
            for text, run in zip(wrapped, runs):
                rows.append((line.style, text, font, font.size * 1.24, ctx.text.measure([text], font)[0], line.opacity, run))
        return rows

    def _layout(self, frame_size: tuple[int, int], ctx: Ctx, lines: Sequence[str | CardLine], progress: float, y: float, size: int):
        w, h = frame_size
        k = w / ctx.theme.reference_width
        rows = self._rows(frame_size, ctx, lines, size)
        tw, th = max((r[4] for r in rows), default=0.0), sum(r[3] for r in rows)
        pad = 24 * k
        cy = h * y + (1 - ease(progress / self._slide)) * 28 * k
        x0 = max(12 * k, w / 2 - tw / 2 - pad)
        box = (x0, cy - th / 2 - pad, min(w - 8 * k, x0 + tw + pad * 2), cy + th / 2 + pad)
        return rows, box, cy - th / 2

    def box(self, frame_size: tuple[int, int], ctx: Ctx, lines: Sequence[str | CardLine], progress: float, y: float, size: int) -> Rect:
        _, box, _ = self._layout(frame_size, ctx, lines, progress, y, size)
        return Rect(*box)

    def paint(self, canvas: Canvas, ctx: Ctx, lines: Sequence[str | CardLine], progress: float, amount: float, y: float, size: int, pulse: float | None) -> None:
        if amount <= 0:
            return
        w, h = canvas.size
        k = w / ctx.theme.reference_width
        rows, box, top = self._layout(canvas.size, ctx, lines, progress, y, size)
        x0, y0, pw = self._draw_scrim(canvas, ctx, box, amount, k)
        rule_w = max(80 * k, pw) * ease(progress / self._slide)
        self._draw_top_rule(canvas, ctx, x0, y0, rule_w, amount, k)
        left_x = box[0] + 12 * k
        for row in rows:
            if row[0] == "rule":
                self._draw_divider(canvas, ctx, left_x, top + row[3] / 2, (box[2] - box[0]) * 0.85, amount, k)
            else:
                self._draw_left_row(canvas, ctx, row, left_x, top + row[3] / 2, amount, k)
            top += row[3]

    @staticmethod
    def _draw_scrim(canvas: Canvas, ctx: Ctx, box: tuple[float, float, float, float], amount: float, k: float) -> tuple[int, int, int]:
        w, h = canvas.size
        pad_x, pad_y = 6 * k, 4 * k
        x0, y0 = max(0, round(box[0] - pad_x)), max(0, round(box[1] - pad_y))
        x1, y1 = min(w, round(box[2] + pad_x)), min(h, round(box[3] + pad_y))
        if x1 <= x0 or y1 <= y0:
            return x0, y0, 0
        pw, ph = x1 - x0, y1 - y0
        rect = Image.new("RGBA", (pw, ph), (*ctx.theme.background, round(195 * amount)))
        canvas.composite(ImagePatch(rect, (x0, y0)))
        return x0, y0, pw

    @staticmethod
    def _draw_top_rule(canvas: Canvas, ctx: Ctx, x: float, y: float, width: float, amount: float, k: float) -> None:
        rw, rh = max(2, round(width)), max(2, round(2 * k))
        im = Image.new("RGBA", (rw, rh), (*ctx.theme.accent, round(210 * amount)))
        canvas.composite(ImagePatch(im, (round(x), round(y))))

    @staticmethod
    def _draw_divider(canvas: Canvas, ctx: Ctx, x: float, y: float, width: float, amount: float, k: float) -> None:
        rw = max(2, round(width))
        im = Image.new("RGBA", (rw, max(1, round(k))), (*ctx.theme.text, round(55 * amount)))
        canvas.composite(ImagePatch(im, (round(x), round(y))))

    def _draw_left_row(self, canvas: Canvas, ctx: Ctx, row: tuple, x: float, cy: float, amount: float, k: float) -> None:
        style, text, font, _, width, op, runs = row
        stroke = max(1, round(1 * k))
        base = ctx.theme.accent if self.ROLES[style][2] else ctx.theme.text
        if not runs:
            st = TextStyle(base, round(255 * amount * op), ctx.theme.stroke, stroke)
            canvas.composite(ctx.text.render_lines(canvas.size, [text], font, (x + width / 2, cy), st, 1.24))
            return
        for s, e, hot in runs:
            seg = text[s:e]
            s += len(seg) - len(seg.lstrip())
            e -= len(seg) - len(seg.rstrip())
            if e > s:
                cx = x + (font.getlength(text[:s]) + font.getlength(text[:e])) / 2
                st = TextStyle(ctx.theme.accent if hot else base, round(255 * amount * (1.0 if hot else op)), ctx.theme.stroke, stroke)
                canvas.composite(ctx.text.render_lines(canvas.size, [text[s:e]], font, (cx, cy), st, 1.24))
