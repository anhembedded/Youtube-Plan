"""The abstraction that measures how much two frames differ (D-191 3.4, VK-109)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from PIL import Image

__all__ = ["FrameDiff"]


class FrameDiff(ABC):
    """Compares two frames of the same size.

    >>> sorted(FrameDiff.__abstractmethods__)
    ['measure']
    """

    @abstractmethod
    def measure(self, a: Image.Image, b: Image.Image) -> tuple[float, float]:
        """`(mean, changed)`: the mean absolute difference over the three colour channels (0 to 255) and the share of pixels (0 to 1) that differ at all, in any channel (threshold 0). Two
        frames of different sizes are a `ValueError`."""
