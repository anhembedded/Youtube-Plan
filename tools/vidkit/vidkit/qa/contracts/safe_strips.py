"""The port that turns the strips of a pack into rectangles of a frame, for the lint rule and for the `--safe-zone` overlay (VK-108, VK-182)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping

from vidkit.core import Rect

__all__ = ["SafeStrips"]


class SafeStrips(ABC):
    """One reading of `top`, `bottom`, `left`, `right` (pixels of the reference frame) into the rectangles they cover on a frame.

    >>> sorted(SafeStrips.__abstractmethods__)
    ['strips']
    """

    @abstractmethod
    def strips(self, size: tuple[int, int], area: Mapping[str, float]) -> list[tuple[str, Rect]]:
        """The `(side, rectangle)` of every strip of `area` that has a size on a frame of `size` pixels; the sides are the keys of `area`; a side of 0 is left out."""
