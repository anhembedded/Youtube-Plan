"""Contract for mapping scene time to clip time (VK-134, D-199 section 3.7)."""
from __future__ import annotations

from abc import ABC, abstractmethod

__all__ = ["TimeRemapper"]


class TimeRemapper(ABC):
    """Says which second of the clip shows `local` seconds into the layer.

    >>> TimeRemapper.source_time.__name__
    'source_time'
    """

    @abstractmethod
    def source_time(self, local: float) -> float:
        """The clip second shown `local` seconds after the layer starts (0 or more)."""

    @abstractmethod
    def max_source(self, length: float) -> float:
        """The latest clip second that is shown during a layer of `length` seconds, so the right amount of clip is opened."""

    @abstractmethod
    def describe(self) -> str:
        """The mapping in one line, for `--info`."""
