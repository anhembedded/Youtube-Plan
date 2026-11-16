"""The drawn part of a layer: a small image and where it goes (EPIC-014)."""
from __future__ import annotations

from dataclasses import dataclass

from PIL import Image

from vidkit.core import Rect

__all__ = ["Ink"]


@dataclass(frozen=True)
class Ink:
    """The pixels a layer really covers: `image` cropped to its bounding box (None when nothing is drawn), `origin` its top-left corner on the frame, and `bounds` the
    rectangle of the visible ink (`TextRenderer.ink_bounds`). Never changed after it is made.

    >>> Ink(None, (0, 0), None).image is None
    True
    """
    image: Image.Image | None
    origin: tuple[int, int]
    bounds: Rect | None
