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

    def sea_glow(self, theme: Theme) -> Colour | None:
        """Lighter colour at the top of the water for a soft vertical glow; `None` (the default) keeps the water flat."""
        return None

    def grid_alpha(self) -> float:
        """Opacity (0 to 1) of the faint coordinate grid drawn over the water; 0 (the default) draws only the ticks."""
        return 0.0

    def tidy_ticks(self) -> bool:
        """Whether latitude numbers are right-aligned against their ticks so the plate edge never cuts them (default no)."""
        return False

    def tilt_degrees(self) -> float:
        """How far the plate leans back, in degrees (the glass look uses about 5); 0 (the default) keeps it flat."""
        return 0.0

    def bloom(self) -> Colour | None:
        """The colour of the light spilled by bright lines; `None` (the default) adds no bloom."""
        return None

    def bevel(self) -> Colour | None:
        """The colour of a machined edge round the plate; `None` (the default) draws none."""
        return None

    def textured_relief(self) -> bool:
        """Whether `MapPlate` paints a textured antique-vellum terrain and coastal drop-shadow surface (default False)."""
        return False

    def zone_fill_alpha(self) -> float | None:
        """Opacity (0 to 1) of a matte translucent Contact Sphere disc in `draw_zone`; `None` (the default) keeps a radial glow."""
        return None

    def zone_colour(self, theme: Theme) -> Colour | None:
        """Default RGB colour for `draw_zone` discs when a zone omits `colour`; `None` (the default) falls back to bloom/route."""
        return None
