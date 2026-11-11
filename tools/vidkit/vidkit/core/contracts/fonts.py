"""The abstract font supplier."""
from __future__ import annotations

from abc import ABC, abstractmethod

from PIL import ImageFont

__all__ = ["FontSource"]


class FontSource(ABC):
    """Gives a font at a pixel size; `bold` picks the heavy face.

    >>> sorted(FontSource.__abstractmethods__)
    ['load']
    """

    @abstractmethod
    def load(self, size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
        """A font of `size` pixels; raises VidkitError when none can be found."""
