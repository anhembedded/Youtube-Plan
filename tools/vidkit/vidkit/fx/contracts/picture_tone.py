"""Contract of a picture tone: a way to dim or tone-map a loaded picture before an effect uses it (VK-72, EPIC-018H)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.core import Picture

__all__ = ["PictureTone"]


class PictureTone(ABC):
    """Turns a picture into another picture (a dimmed or night-toned chart) without redrawing its content.

    >>> sorted(PictureTone.__abstractmethods__)
    ['apply']
    """

    @abstractmethod
    def apply(self, picture: Picture) -> Picture:
        """The toned picture, with the backdrop colour measured from its own corners."""
