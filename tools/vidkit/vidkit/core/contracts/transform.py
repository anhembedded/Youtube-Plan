"""The abstract 2D coordinate map (VK-04)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from PIL import Image

from ..models.rect import Rect

__all__ = ["Transform"]


class Transform(ABC):
    """A map from source pixels to frame pixels that can resample an image.

    >>> sorted(Transform.__abstractmethods__)
    ['apply_point', 'inverse', 'map_rect', 'warp']
    """

    @abstractmethod
    def apply_point(self, x: float, y: float) -> tuple[float, float]:
        """Map one point; no rounding."""

    @abstractmethod
    def map_rect(self, rect: Rect) -> Rect:
        """The bounding box of the four mapped corners."""

    @abstractmethod
    def inverse(self) -> "Transform":
        """The map back; raises ValueError when there is none."""

    @abstractmethod
    def warp(self, image: Image.Image, size: tuple[int, int]) -> Image.Image:
        """Resample an RGBA image into a transparent RGBA image of `size`."""
