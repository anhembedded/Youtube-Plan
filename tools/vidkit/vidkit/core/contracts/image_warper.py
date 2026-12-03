"""The abstract resampler that maps a whole image through an affine map into a transparent frame-sized image (VK-155, D-205 section 3.2)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from PIL import Image

from ..contracts.transform import Transform

__all__ = ["ImageWarper"]


class ImageWarper(ABC):
    """Draws `image` through `transform` into a transparent RGBA image of `size`; alpha is premultiplied while resampling so edges stay clean.

    >>> sorted(ImageWarper.__abstractmethods__)
    ['warp']
    """

    @abstractmethod
    def warp(self, transform: Transform, image: Image.Image, size: tuple[int, int]) -> Image.Image:
        """The warped RGBA image; `ValueError` when `transform` has no inverse."""
