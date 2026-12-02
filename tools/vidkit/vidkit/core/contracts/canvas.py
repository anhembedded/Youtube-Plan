"""The abstract surface layers are composited onto (VK-05)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from PIL import Image

from ..models.patch import ImagePatch
from ..models.types import Colour

__all__ = ["Canvas"]


class Canvas(ABC):
    """An opaque RGBA surface; compositing onto it never leaves a hole.

    >>> sorted(Canvas.__abstractmethods__)
    ['composite', 'fill', 'image', 'paste', 'replace', 'size']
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
    def composite(self, layer: Image.Image | ImagePatch, opacity: float = 1.0) -> None:
        """Alpha-composite a same-size RGBA layer or positioned ImagePatch on top, scaling its alpha by `opacity`."""

    @abstractmethod
    def replace(self, image: Image.Image) -> None:
        """Replace the whole surface with a same-size RGBA image, alpha included; on a surface that is opaque (not made by `create_clear`) the alpha is forced to 255, so no hole opens."""

    @abstractmethod
    def paste(self, image: Image.Image | ImagePatch, origin: tuple[int, int] | None = None) -> None:
        """Replace the region at `origin` (or patch.position) with an opaque image or patch; what falls outside is cut off."""
