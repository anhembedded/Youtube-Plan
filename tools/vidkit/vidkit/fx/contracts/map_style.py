"""Strategy contract for MapPlate colour palettes (EPIC-018A, PRO-006)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.core import Colour, Theme

__all__ = ["MapStyle"]


class MapStyle(ABC):
    """Colour palette strategy for `MapPlate` (FX-08).

    >>> sorted(MapStyle.__abstractmethods__)
    ['coastline', 'eyebrow', 'ink', 'land_fill', 'plate_fill', 'route', 'sea_fill']
    """

    @abstractmethod
    def plate_fill(self, theme: Theme) -> Colour:
        """Outer plate background fill colour."""

    @abstractmethod
    def sea_fill(self, theme: Theme) -> Colour:
        """Map window (sea/water) fill colour."""

    @abstractmethod
    def land_fill(self, theme: Theme) -> Colour:
        """Land polygon fill colour."""

    @abstractmethod
    def coastline(self, theme: Theme) -> Colour:
        """Land polygon outline and graticule colour."""

    @abstractmethod
    def ink(self, theme: Theme) -> Colour:
        """Primary text, neatline, borders and scale bar primary colour."""

    @abstractmethod
    def route(self, theme: Theme) -> Colour:
        """Dashed route line colour."""

    @abstractmethod
    def eyebrow(self, theme: Theme) -> Colour:
        """Figure eyebrow ('FIG. 1') text colour."""
