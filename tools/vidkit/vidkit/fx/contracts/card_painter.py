"""The abstract painter of a text card."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence

from vidkit.core import Canvas, Ctx, Rect

from ..models.card_line import CardLine

__all__ = ["CardPainter"]


class CardPainter(ABC):
    """Draws a translucent panel with wrapped text on a canvas.

    >>> sorted(CardPainter.__abstractmethods__)
    ['box', 'paint']
    """

    @abstractmethod
    def paint(self, canvas: Canvas, ctx: Ctx, lines: Sequence[str | CardLine], progress: float, amount: float, y: float, size: int, pulse: float | None) -> None:
        """Draw `lines` (a plain string is a `strong` line; a `CardLine` names its role, a `rule` is a divider) on a panel centred at fraction `y` of the height with text of `size` pixels (on the theme's reference frame). `progress` is the seconds
        since the card appeared (it drives the slide-in), `amount` its visibility 0..1, and `pulse` (None for none) the seconds a ring around the panel
        takes to grow and fade."""

    @abstractmethod
    def box(self, frame_size: tuple[int, int], ctx: Ctx, lines: Sequence[str | CardLine], progress: float, y: float, size: int) -> Rect:
        """The rectangle the card's panel covers at `progress` seconds after it appeared on a frame of `frame_size` (what the overlap lint reads)."""

    @property
    def slide_seconds(self) -> float:
        """Seconds from card start during which the card slides into place (0 when static from the start)."""
        return 0.0

    @property
    def supports_pulse(self) -> bool:
        """True when the painter draws an animated pulse ring when `pulse` is set."""
        return False

    def clear_cache(self) -> None:
        """Clears any transient render cache held by this painter."""
        pass
