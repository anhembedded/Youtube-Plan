"""Values that style drawn text."""
from __future__ import annotations

from dataclasses import dataclass

from .types import Colour

__all__ = ["TextShadow", "TextStyle"]


@dataclass(frozen=True)
class TextShadow:
    """A blurred shadow: the glyphs thickened by `spread` pixels, offset by `dx`, `dy`, blurred by `blur`.

    >>> TextShadow((0, 0, 0), alpha=230, blur=6, spread=8, dx=3, dy=4).spread
    8
    """
    colour: Colour
    alpha: int = 230
    blur: float = 6.0
    spread: int = 8
    dx: int = 3
    dy: int = 4

    def __post_init__(self) -> None:
        if not 0 <= self.alpha <= 255 or self.blur < 0 or self.spread < 0:
            raise ValueError("a text shadow needs alpha 0..255, blur >= 0 and spread >= 0")


@dataclass(frozen=True)
class TextStyle:
    """Fill, opacity (0..255), outline and an optional shadow.

    >>> TextStyle((255, 255, 255), 255, (20, 20, 20), 3).stroke_width
    3
    """
    fill: Colour
    alpha: int = 255
    stroke: Colour = (20, 20, 20)
    stroke_width: int = 0
    shadow: TextShadow | None = None

    def __post_init__(self) -> None:
        if not 0 <= self.alpha <= 255 or self.stroke_width < 0:
            raise ValueError("a text style needs alpha 0..255 and stroke_width >= 0")
