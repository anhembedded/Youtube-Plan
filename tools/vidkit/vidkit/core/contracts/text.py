"""The abstract text drawer (VK-05)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence

from PIL import Image, ImageFont

from ..models.patch import ImagePatch
from ..models.rect import Rect
from ..models.text import TextStyle

__all__ = ["TextRenderer", "Font"]

Font = ImageFont.FreeTypeFont | ImageFont.ImageFont


class TextRenderer(ABC):
    """Draws and measures text. Text is drawn on its own transparent layer, never straight onto a frame.

    >>> sorted(TextRenderer.__abstractmethods__)
    ['ink_bounds', 'measure', 'render', 'render_lines', 'wrap']
    """

    @abstractmethod
    def render(self, size: tuple[int, int], text: str, font: Font, centre: tuple[float, float], style: TextStyle) -> ImagePatch:
        """An ImagePatch containing only the text bounding box and shadow margin, positioned at its canvas coordinates."""

    @abstractmethod
    def render_lines(self, size: tuple[int, int], lines: Sequence[str], font: Font, centre: tuple[float, float], style: TextStyle,
                     line_height: float = 1.15) -> ImagePatch:
        """An ImagePatch containing the multi-line block and shared shadow, positioned at its canvas coordinates."""

    @abstractmethod
    def wrap(self, text: str, font: Font, max_width: float, balance: bool = True) -> list[str]:
        """Break `text` into lines no wider than `max_width` (a single word wider than that stands alone); an exact two-line result is rebalanced
        when `balance` is true. Empty text gives `[""]`."""

    @abstractmethod
    def measure(self, lines: Sequence[str], font: Font, line_height: float = 1.15) -> tuple[float, float]:
        """`(width of the widest line, number of lines x font size x line_height)` in pixels."""

    @abstractmethod
    def ink_bounds(self, layer: Image.Image | ImagePatch) -> Rect | None:
        """The bounding box of the pixels with alpha above 32, or `None` when there are none."""
