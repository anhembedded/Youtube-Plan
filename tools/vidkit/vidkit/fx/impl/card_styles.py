"""Built-in card and tag styles for panel and museum label themes (PRB-9, EPIC-016G)."""
from __future__ import annotations

from vidkit.core import Colour, Theme

from ..contracts.card_style import CardStyle

__all__ = ["LabelCardStyle", "PanelCardStyle"]


class PanelCardStyle(CardStyle):
    """Translucent dark panel surface with sans-serif detail typography.

    >>> PanelCardStyle().detail_font_role()
    'sans'
    """

    def fill(self, theme: Theme) -> Colour:
        return theme.background

    def outline(self, theme: Theme) -> Colour:
        return theme.stroke

    def ink(self, theme: Theme) -> Colour:
        return theme.text

    def accent(self, theme: Theme) -> Colour:
        return theme.accent

    def stripe_width(self, scale: float) -> int:
        return 0

    def detail_font_role(self) -> str:
        return "sans"


class LabelCardStyle(CardStyle):
    """Flat museum paper label surface with left accent stripe and serif detail typography.

    >>> LabelCardStyle().detail_font_role()
    'serif'
    """

    def fill(self, theme: Theme) -> Colour:
        return theme.paper

    def outline(self, theme: Theme) -> Colour:
        return theme.rule

    def ink(self, theme: Theme) -> Colour:
        return theme.ink

    def accent(self, theme: Theme) -> Colour:
        return theme.accent_deep

    def stripe_width(self, scale: float) -> int:
        return max(4, round(5 * scale))

    def detail_font_role(self) -> str:
        return "serif"
