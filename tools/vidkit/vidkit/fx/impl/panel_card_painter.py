"""A rounded translucent panel with text."""
from __future__ import annotations

from collections.abc import Sequence

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Ctx, Rect, TextStyle

from ..contracts.card_painter import CardPainter
from .drawing import ease, panel

__all__ = ["PanelCardPainter"]


class PanelCardPainter(CardPainter):
    """Panel in the theme's background and accent colours, text in its text colour; the panel slides up over the first `slide` seconds.

    >>> PanelCardPainter().paint.__name__
    'paint'
    """

    def __init__(self, slide: float = 0.45) -> None:
        self._slide = slide

    def _layout(self, frame_size: tuple[int, int], ctx: Ctx, lines: Sequence[str], progress: float, y: float, size: int):
        """The wrapped rows, the font, the panel box and the centre line of the text."""
        w, h = frame_size
        k = w / ctx.theme.reference_width
        font = ctx.fonts.load(max(8, round(size * k)), bold=True)
        rows = [row for line in lines for row in ctx.text.wrap(line, font, w * 0.74, balance=False)]
        tw, th = ctx.text.measure(rows, font, 1.25)
        pad = 44 * k
        cy = h * y + (1 - ease(progress / self._slide)) * 60 * k
        return rows, font, (w / 2 - tw / 2 - pad, cy - th / 2 - pad, w / 2 + tw / 2 + pad, cy + th / 2 + pad), cy

    def box(self, frame_size: tuple[int, int], ctx: Ctx, lines: Sequence[str], progress: float, y: float, size: int) -> Rect:
        return Rect(*self._layout(frame_size, ctx, lines, progress, y, size)[2])

    def paint(self, canvas: Canvas, ctx: Ctx, lines: Sequence[str], progress: float, amount: float, y: float, size: int, pulse: float | None) -> None:
        w, h = canvas.size
        k = w / ctx.theme.reference_width
        rows, font, box, cy = self._layout(canvas.size, ctx, lines, progress, y, size)
        canvas.composite(panel(canvas.size, box, ctx.theme.background, ctx.theme.accent, amount, 28 * k, max(2, 4 * k), glow=10 * k))
        if pulse:
            phase = progress % pulse / pulse
            grow = 40 * phase * k
            ring = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
            ImageDraw.Draw(ring).rounded_rectangle((box[0] - grow, box[1] - grow, box[2] + grow, box[3] + grow), radius=28 * k + grow,
                                                   outline=ctx.theme.accent + (round(200 * amount * (1 - phase)),), width=max(2, round(3 * k)))
            canvas.composite(ring)
        style = TextStyle(ctx.theme.text, round(255 * amount), ctx.theme.stroke, max(1, round(2 * k)))
        canvas.composite(ctx.text.render_lines(canvas.size, rows, font, (w / 2, cy), style, 1.25))
