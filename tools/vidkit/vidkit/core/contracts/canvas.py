"""The abstract surface layers are composited onto (VK-05)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from PIL import Image

from ..models.types import Colour

__all__ = ["Canvas"]


class Canvas(ABC):
    """An opaque RGBA surface; compositing onto it never leaves a hole.

    >>> sorted(Canvas.__abstractmethods__)
    ['composite', 'fill', 'image', 'paste', 'size']
    """

    @property
    @abstractmethod
    def image(self) -> Image.Image:
        """The pixels built so far (RGBA, alpha 255)."""

    @property
    @abstractmethod
    def size(self) -> tuple[int, int]:
        """Width and height in pixels."""

    @abstractmethod
    def fill(self, colour: Colour) -> None:
        """Paint the whole surface one opaque colour."""

    @abstractmethod
    def composite(self, layer: Image.Image, opacity: float = 1.0, origin: tuple[int, int] | None = None) -> None:
        """Alpha-composite an RGBA layer on top, scaling its alpha by `opacity`. Without `origin` the layer has the size of the canvas; with `origin` (a pair of integers)
        it may be smaller and its top-left corner goes there, and it must lie wholly inside the canvas (`ValueError` otherwise)."""

    @abstractmethod
    def paste(self, image: Image.Image, origin: tuple[int, int]) -> None:
        """Replace the region at `origin` (a pair of integers) with an opaque image that may be smaller than the canvas; what falls outside is cut off."""
