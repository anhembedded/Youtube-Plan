"""Paper (museum label) and dark (battlefield bronze) colour strategies for MapPlate (EPIC-018A)."""
from __future__ import annotations

from vidkit.core import Colour, Theme

from ..contracts.map_style import MapStyle

__all__ = ["DarkMapStyle", "GlassMapStyle", "PaperMapStyle", "VellumMapStyle"]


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


class GlassMapStyle(DarkMapStyle):
    """Tactical glass: charcoal `#0F1216` glass, ivory `#E0D4BA` routes and text, a `#D6A84E` bronze bloom and bevelled edge, a 5 degree tilt (AMN-13 concept, EPIC-018H).
    For a label-free base map only; a chart with printed battle labels is toned with `ChartTone`, never drawn again.

    >>> GlassMapStyle().route(Theme())
    (224, 212, 186)
    """

    def plate_fill(self, theme: Theme) -> Colour:
        return (15, 18, 22)

    def sea_fill(self, theme: Theme) -> Colour:
        return (15, 18, 22)

    def land_fill(self, theme: Theme) -> Colour:
        return (27, 31, 37)

    def coastline(self, theme: Theme) -> Colour:
        return (214, 168, 78)

    def ink(self, theme: Theme) -> Colour:
        return (224, 212, 186)

    def route(self, theme: Theme) -> Colour:
        return (224, 212, 186)

    def sea_glow(self, theme: Theme) -> Colour | None:
        return None

    def tilt_degrees(self) -> float:
        return 5.0

    def bloom(self) -> Colour | None:
        return (214, 168, 78)

    def bevel(self) -> Colour | None:
        return (176, 134, 62)


class VellumMapStyle(MapStyle):
    """Antique vellum parchment, cool stone-olive ocean with coastal drop-shadow, ridged relief, and translucent amber Contact Spheres (VK-90).

    >>> VellumMapStyle().sea_fill(Theme())
    (168, 163, 150)
    """

    def plate_fill(self, theme: Theme) -> Colour:
        return (243, 226, 196)

    def sea_fill(self, theme: Theme) -> Colour:
        return (168, 163, 150)

    def land_fill(self, theme: Theme) -> Colour:
        return (243, 226, 196)

    def coastline(self, theme: Theme) -> Colour:
        return (84, 72, 56)

    def ink(self, theme: Theme) -> Colour:
        return (44, 32, 18)

    def route(self, theme: Theme) -> Colour:
        return (198, 144, 38)

    def eyebrow(self, theme: Theme) -> Colour:
        return (154, 108, 26)

    def textured_relief(self) -> bool:
        return True

    def zone_fill_alpha(self) -> float | None:
        return 0.22

    def zone_colour(self, theme: Theme) -> Colour | None:
        return (226, 166, 78)
