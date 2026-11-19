"""Paper (museum label) and dark (battlefield bronze) colour strategies for MapPlate (EPIC-018A)."""
from __future__ import annotations

from vidkit.core import Colour, Theme

from ..contracts.map_style import MapStyle

__all__ = ["DarkMapStyle", "PaperMapStyle"]


class PaperMapStyle(MapStyle):
    """Light museum-paper palette (default for AMN-8 and existing goldens).

    >>> PaperMapStyle().plate_fill(Theme()) == Theme().paper
    True
    """

    def plate_fill(self, theme: Theme) -> Colour:
        return theme.paper

    def sea_fill(self, theme: Theme) -> Colour:
        return theme.paper

    def land_fill(self, theme: Theme) -> Colour:
        return (round(theme.paper[0] * 0.94), round(theme.paper[1] * 0.94), round(theme.paper[2] * 0.94))

    def coastline(self, theme: Theme) -> Colour:
        return theme.rule

    def ink(self, theme: Theme) -> Colour:
        return theme.ink

    def route(self, theme: Theme) -> Colour:
        return theme.ink

    def eyebrow(self, theme: Theme) -> Colour:
        return theme.accent_deep


class DarkMapStyle(MapStyle):
    """Dark Battlefield Bronze palette for war documentary maps (PRO-006).

    >>> DarkMapStyle().sea_fill(Theme()) == Theme().background
    True
    """

    def plate_fill(self, theme: Theme) -> Colour:
        return (22, 25, 30)

    def sea_fill(self, theme: Theme) -> Colour:
        return theme.background

    def land_fill(self, theme: Theme) -> Colour:
        return (36, 40, 46)

    def coastline(self, theme: Theme) -> Colour:
        return theme.accent

    def ink(self, theme: Theme) -> Colour:
        return theme.text

    def route(self, theme: Theme) -> Colour:
        return theme.accent

    def eyebrow(self, theme: Theme) -> Colour:
        return theme.accent

    def sea_glow(self, theme: Theme) -> Colour:
        return (24, 36, 48)

    def grid_alpha(self) -> float:
        return 0.16

    def tidy_ticks(self) -> bool:
        return True
