"""A rounded translucent panel with lines of different roles."""
from __future__ import annotations

from collections.abc import Sequence

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Ctx, Rect, TextStyle

from ..contracts.card_painter import CardPainter
from ..models.card_line import CardLine
from .drawing import ease, panel

__all__ = ["PanelCardPainter"]

RULE_GAP = 0.42     # a divider takes this share of the text size above and below its line


class PanelCardPainter(CardPainter):
    """Panel in the theme's background and accent colours; each line in the role it names (a plain string is a `strong` line) and a divider for a `rule`; the panel slides up
    over the first `slide` seconds.

    >>> PanelCardPainter().paint.__name__
    'paint'
    """

    # role: (size relative to the card's text size, bold, accent colour). The plain line is `strong`: bold, the text colour, the card size.
    ROLES = {"title": (1.12, True, True), "strong": (1.0, True, False), "body": (0.86, False, False), "accent": (0.8, False, True)}

    def __init__(self, slide: float = 0.45) -> None:
        self._slide = slide

    @staticmethod
    def _as_lines(lines: Sequence[str | CardLine]) -> list[CardLine]:
        return [x if isinstance(x, CardLine) else CardLine(str(x)) for x in lines]

    def _rows(self, frame_size: tuple[int, int], ctx: Ctx, lines: Sequence[str | CardLine], size: int) -> list[tuple]:
        """Each row as (role, text, font, height, width): the lines wrapped inside 74 % of the frame width, a divider as one row with no text."""
        w = frame_size[0]
        k = w / ctx.theme.reference_width
        rows = []
        for line in self._as_lines(lines):
            if line.style == "rule":
                rows.append(("rule", "", None, size * k * RULE_GAP * 2, 0.0))
                continue
            scale, bold, _ = self.ROLES[line.style]
            font = ctx.fonts.load(max(8, round(size * scale * k)), bold=bold)
            for text in ctx.text.wrap(line.text, font, w * 0.74, balance=False):
                rows.append((line.style, text, font, font.size * 1.25, ctx.text.measure([text], font)[0]))
        return rows

    def _layout(self, frame_size: tuple[int, int], ctx: Ctx, lines: Sequence[str | CardLine], progress: float, y: float, size: int):
        """The rows, the panel box and the top of the first row."""
        w, h = frame_size
        k = w / ctx.theme.reference_width
        rows = self._rows(frame_size, ctx, lines, size)
        tw, th = max((r[4] for r in rows), default=0.0), sum(r[3] for r in rows)
        pad = 44 * k
        cy = h * y + (1 - ease(progress / self._slide)) * 60 * k
        box = (w / 2 - tw / 2 - pad, cy - th / 2 - pad, w / 2 + tw / 2 + pad, cy + th / 2 + pad)
        return rows, box, cy - th / 2

    def box(self, frame_size: tuple[int, int], ctx: Ctx, lines: Sequence[str | CardLine], progress: float, y: float, size: int) -> Rect:
        return Rect(*self._layout(frame_size, ctx, lines, progress, y, size)[1])

    def _ring(self, canvas: Canvas, ctx: Ctx, box, progress: float, amount: float, pulse: float, k: float) -> None:
        phase = progress % pulse / pulse
        grow = 40 * phase * k
        ring = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        ImageDraw.Draw(ring).rounded_rectangle((box[0] - grow, box[1] - grow, box[2] + grow, box[3] + grow), radius=28 * k + grow,
                                               outline=ctx.theme.accent + (round(200 * amount * (1 - phase)),), width=max(2, round(3 * k)))
        canvas.composite(ring)

    def _rule(self, canvas: Canvas, ctx: Ctx, box, top: float, amount: float, k: float) -> None:
        layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        pad = 30 * k
        ImageDraw.Draw(layer).line((box[0] + pad, top, box[2] - pad, top), fill=ctx.theme.accent + (round(150 * amount),), width=max(1, round(2 * k)))
        canvas.composite(layer)

    def paint(self, canvas: Canvas, ctx: Ctx, lines: Sequence[str | CardLine], progress: float, amount: float, y: float, size: int, pulse: float | None) -> None:
        w, _ = canvas.size
        k = w / ctx.theme.reference_width
        rows, box, top = self._layout(canvas.size, ctx, lines, progress, y, size)
        canvas.composite(panel(canvas.size, box, ctx.theme.background, ctx.theme.accent, amount, 28 * k, max(2, 4 * k), glow=10 * k))
        if pulse:
            self._ring(canvas, ctx, box, progress, amount, pulse, k)
        for role, text, font, height, _ in rows:
            if role == "rule":
                self._rule(canvas, ctx, box, top + height / 2, amount, k)
            else:
                colour = ctx.theme.accent if self.ROLES[role][2] else ctx.theme.text
                style = TextStyle(colour, round(255 * amount), ctx.theme.stroke, max(1, round(2 * k)))
                canvas.composite(ctx.text.render_lines(canvas.size, [text], font, (w / 2, top + height / 2), style, 1.25))
            top += height
