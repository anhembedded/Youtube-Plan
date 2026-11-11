"""The abstract text drawer (VK-05)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from PIL import Image, ImageFont

from ..models.types import Colour

__all__ = ["TextRenderer"]


class TextRenderer(ABC):
    """Draws text on its own transparent layer, never straight onto a frame.

    >>> sorted(TextRenderer.__abstractmethods__)
    ['render']
    """

    @abstractmethod
    def render(self, size: tuple[int, int], text: str, font: ImageFont.FreeTypeFont | ImageFont.ImageFont, centre: tuple[float, float],
               fill: Colour = (255, 255, 255), alpha: int = 255, stroke: Colour = (20, 20, 20), stroke_width: int = 0) -> Image.Image:
        """A transparent RGBA layer of `size` with `text` centred at `centre`; `alpha` is the text opacity, 0 to 255."""
