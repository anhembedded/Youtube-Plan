"""A card painter that confines another painter to one column of the frame (VK-69)."""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import replace

from vidkit.core import Canvas, Ctx, Rect

from ..contracts.card_painter import CardPainter
from ..models.card_line import CardLine
from .column_canvas import ColumnCanvas

__all__ = ["ColumnCardPainter"]


class ColumnCardPainter(CardPainter):
    """Paints the cards of `inner` in the strip between the fractions `left` and `right` of the frame width, as if the strip were a frame of its own: the card is centred in the strip and its text wraps inside
    it. The theme's reference width is narrowed in the same ratio, so the text keeps the size it has on the full frame (a phone still reads it).

    >>> from vidkit.fx import PanelCardPainter
    >>> ColumnCardPainter(PanelCardPainter(), 0.0, 0.5).slide_seconds
    0.45
    """

    def __init__(self, inner: CardPainter, left: float, right: float) -> None:
        self._inner, self._left, self._right = inner, left, right

    @property
    def slide_seconds(self) -> float:
        return self._inner.slide_seconds

    @property
    def supports_pulse(self) -> bool:
        return self._inner.supports_pulse

    def clear_cache(self) -> None:
        self._inner.clear_cache()

    def _strip(self, frame_size: tuple[int, int]) -> tuple[int, int]:
        """Left edge and width in pixels of the column on a frame of `frame_size`."""
        x0 = round(frame_size[0] * self._left)
        return x0, round(frame_size[0] * self._right) - x0

    def _narrow(self, ctx: Ctx) -> Ctx:
        theme = ctx.theme
        return replace(ctx, theme=replace(theme, reference_width=max(1, round(theme.reference_width * (self._right - self._left)))))

    def box(self, frame_size: tuple[int, int], ctx: Ctx, lines: Sequence[str | CardLine], progress: float, y: float, size: int) -> Rect:
        x0, width = self._strip(frame_size)
        inner = self._inner.box((width, frame_size[1]), self._narrow(ctx), lines, progress, y, size)
        return Rect(inner.x0 + x0, inner.y0, inner.x1 + x0, inner.y1)

    def paint(self, canvas: Canvas, ctx: Ctx, lines: Sequence[str | CardLine], progress: float, amount: float, y: float, size: int, pulse: float | None) -> None:
        x0, width = self._strip(canvas.size)
        self._inner.paint(ColumnCanvas(canvas, x0, width), self._narrow(ctx), lines, progress, amount, y, size, pulse)
