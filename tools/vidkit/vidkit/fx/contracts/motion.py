"""The abstract camera motion of an image."""
from __future__ import annotations

from abc import abstractmethod

from vidkit.core import Effect

__all__ = ["Motion"]


class Motion(Effect):
    """Gives the zoom factor of an image at a time since its start.

    >>> sorted(Motion.__abstractmethods__)
    ['fx_id', 'scale_at', 'title']
    """

    @abstractmethod
    def scale_at(self, t: float) -> float:
        """Zoom factor at `t` seconds since the layer started; 1.0 means the fitted size."""

    @property
    def moving(self) -> bool:
        """True when the zoom differs between the start and one second later (a still motion keeps it at 1.0).

        >>> from vidkit.fx import MicroPush
        >>> (MicroPush(0.03).moving, MicroPush(0.0).moving)
        (True, False)
        """
        return self.scale_at(1.0) != self.scale_at(0.0)
