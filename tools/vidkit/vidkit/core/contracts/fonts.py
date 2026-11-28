"""The abstract font supplier."""
from __future__ import annotations

from abc import ABC, abstractmethod

from PIL import ImageFont

__all__ = ["FONT_ROLES", "FontSource", "RoleFontSource"]

FONT_ROLES = ("sans", "sans_bold", "serif", "serif_semibold", "serif_italic", "display")


class FontSource(ABC):
    """Gives a font at a pixel size; `bold` picks the heavy face.

    >>> sorted(FontSource.__abstractmethods__)
    ['load']
    """

    @abstractmethod
    def load(self, size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
        """A font of `size` pixels; raises VidkitError when none can be found."""

    def load_role(self, role: str, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
        """A font of `size` pixels for `role`; defaults to load() using bold for heavy roles."""
        return self.load(size, bold=role in ("sans_bold", "serif_semibold", "display"))


class RoleFontSource(FontSource):
    """Gives a font by typographic role (sans, sans_bold, serif, serif_semibold, serif_italic, display) and pixel size.

    >>> sorted(RoleFontSource.__abstractmethods__)
    ['load_role']
    """

    @abstractmethod
    def load_role(self, role: str, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
        """A font of `size` pixels for the given `role`; raises VidkitError when none can be found."""

    def load(self, size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
        """Backward-compatible load delegating to role 'sans_bold' if bold else 'sans'."""
        return self.load_role("sans_bold" if bold else "sans", size)
