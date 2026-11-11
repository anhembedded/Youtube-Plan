"""Plain data of the niche module."""
from __future__ import annotations

from dataclasses import dataclass

from vidkit.core import Composition, Picture, Theme

__all__ = ["NicheProfile", "SingleObjectRequest"]


@dataclass(frozen=True)
class NicheProfile:
    """The look of one niche; `project` turns it into the `Theme` that `core` uses.

    >>> NicheProfile("AMN-8", "BeVietnamPro").to_theme().title_y
    400
    """
    name: str
    font_family: str
    background: tuple[int, int, int] = (18, 22, 26)
    title_y: int = 400
    source_y: int = 90

    def to_theme(self) -> Theme:
        return Theme(background=self.background, title_y=self.title_y, source_y=self.source_y)


@dataclass(frozen=True)
class SingleObjectRequest:
    """One picture, one caption and its source, on a composition.

    >>> from PIL import Image
    >>> r = SingleObjectRequest(Picture(Image.new("RGBA", (2, 2)), (0, 0, 0)), "Hi", "The Met", Composition(10, 20, 30, 2.0))
    >>> r.source
    'The Met'
    """
    picture: Picture
    caption: str
    source: str
    composition: Composition
