"""The abstract font supplier."""
from __future__ import annotations

from abc import ABC, abstractmethod

from PIL import ImageFont

from ..models.errors import VidkitError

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

    def faces(self) -> tuple[ImageFont.FreeTypeFont | ImageFont.ImageFont, ...]:
        """Every face this source can give, at one size: the lint for missing characters asks whether any of them has a glyph (VK-108).

        >>> len(FontSource.faces.__doc__) > 0
        True
        """
        return (self.load(48), self.load(48, bold=True))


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

    def faces(self) -> tuple[ImageFont.FreeTypeFont | ImageFont.ImageFont, ...]:
        """The face of every typographic role that can be found; a role with no font file is left out."""
        out = []
        for role in FONT_ROLES:
            try:
                out.append(self.load_role(role, 48))
            except VidkitError:
                continue
        return tuple(out)
