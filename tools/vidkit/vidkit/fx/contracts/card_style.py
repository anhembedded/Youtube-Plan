"""Strategy port for card and tag surface styling (PRB-9, EPIC-016G)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.core import Colour, Theme

__all__ = ["CardStyle"]


class CardStyle(ABC):
    """Supplies surface colours, accent stripe width, and detail font role for Dateline and SourceTag.

    >>> from vidkit.fx import PanelCardStyle
    >>> isinstance(PanelCardStyle(), CardStyle)
    True
    """

    @abstractmethod
    def fill(self, theme: Theme) -> Colour:
        """Background fill colour of the card or tag."""

    @abstractmethod
    def outline(self, theme: Theme) -> Colour:
        """Border outline colour of the card or tag."""

    @abstractmethod
    def ink(self, theme: Theme) -> Colour:
        """Primary text colour on the card or tag."""

    @abstractmethod
    def accent(self, theme: Theme) -> Colour:
        """Secondary accent text colour on the card or tag."""

    @abstractmethod
    def stripe_width(self, scale: float) -> int:
        """Left accent stripe width in pixels (0 when no stripe)."""

    @abstractmethod
    def detail_font_role(self) -> str:
        """Font role name for detail text (e.g. 'sans' or 'serif')."""
