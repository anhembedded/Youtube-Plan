"""Card text with no panel behind it (VK-81)."""
from __future__ import annotations

from collections.abc import Sequence

from vidkit.core import Canvas, Ctx

from ..models.card_line import CardLine
from .panel_card_painter import PanelCardPainter

__all__ = ["BareCardPainter"]


class BareCardPainter(PanelCardPainter):
    """The lines of a card in the same roles, sizes and wrapping as the panel card, but with no panel, outline, ring or divider: only the text, in place from the first
    frame. Used for faint figures on a dark ground, where a translucent panel would show as a grey box.

    >>> BareCardPainter().slide_seconds
    0.0
    """

    @property
    def slide_seconds(self) -> float:
        return 0.0

    @property
    def supports_pulse(self) -> bool:
        return False

    def paint(self, canvas: Canvas, ctx: Ctx, lines: Sequence[str | CardLine], progress: float, amount: float, y: float, size: int, pulse: float | None) -> None:
        k = canvas.size[0] / ctx.theme.reference_width
        rows, _, top = self._layout(canvas.size, ctx, lines, self._slide, y, size)
        for row in rows:
            if row[0] != "rule":
                for patch in self._row_patches(ctx, canvas.size, row, top + row[3] / 2, amount, k):
                    canvas.composite(patch)
            top += row[3]
