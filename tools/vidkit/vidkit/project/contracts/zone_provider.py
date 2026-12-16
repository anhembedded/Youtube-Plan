"""Port: the strips of the frame a draft paints in red, from the niche pack (VK-182)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models.niche_pack import NichePack

__all__ = ["ZoneProvider"]


class ZoneProvider(ABC):
    """Reads the safe zone of a pack as rectangles of the frame being drawn.

    >>> sorted(ZoneProvider.__abstractmethods__)
    ['zones']
    """

    @abstractmethod
    def zones(self, pack: NichePack, frame: tuple[int, int]) -> tuple[tuple[int, int, int, int], ...]:
        """`(x, y, width, height)` in pixels of `frame` (the size after `--draft-scale`) of every strip the pack names for the frame's orientation.

        Raises `VidkitError`, with a fix, when the pack names no safe zone or none for this orientation."""
