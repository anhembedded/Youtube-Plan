"""The abstract camera motion of an image."""
from __future__ import annotations

from abc import ABC, abstractmethod

__all__ = ["Motion"]


class Motion(ABC):
    """Gives the zoom factor of an image at a time since its start.

    >>> sorted(Motion.__abstractmethods__)
    ['scale_at']
    """

    @abstractmethod
    def scale_at(self, t: float) -> float:
        """Zoom factor at `t` seconds since the layer started; 1.0 means the fitted size."""
