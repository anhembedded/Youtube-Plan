"""The abstract painter of a text card."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence

from vidkit.core import Canvas, Ctx

__all__ = ["CardPainter"]


class CardPainter(ABC):
    """Draws a translucent panel with wrapped text on a canvas.

    >>> sorted(CardPainter.__abstractmethods__)
    ['paint']
    """

    @abstractmethod
    def paint(self, canvas: Canvas, ctx: Ctx, lines: Sequence[str], progress: float, amount: float, y: float, size: int, pulse: float | None) -> None:
        """Draw `lines` on a panel centred at fraction `y` of the height with text of `size` pixels (on the theme's reference frame). `progress` is the seconds
        since the card appeared (it drives the slide-in), `amount` its visibility 0..1, and `pulse` (None for none) the seconds a ring around the panel
        takes to grow and fade."""
