"""The abstract finder that lays a hand-given line on the line printed in a picture (FX-18)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence

__all__ = ["TrackSnapper"]


class TrackSnapper(ABC):
    """Moves a list of points, read by eye from a picture, onto the printed line they were meant to follow.

    >>> sorted(TrackSnapper.__abstractmethods__)
    ['snap']
    """

    @abstractmethod
    def snap(self, points: Sequence[tuple[float, float]], reach: float) -> list[tuple[float, float]]:
        """A smooth line of points in picture pixels that lies on the darkest ridge within `reach` (a share of the picture width, 0 to 0.1) either side of the given
        line. The first point stays where it is as far as the ridge allows; the same input gives the same output (VK-01)."""
