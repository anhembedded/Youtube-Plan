"""The abstract scheduler: scene boundaries in seconds to whole-frame slots (VK-10)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence

from ..models.slots import Slot

__all__ = ["Scheduler"]


class Scheduler(ABC):
    """Turns boundaries (video seconds, first exactly 0.0, strictly increasing) into contiguous slots.

    >>> sorted(Scheduler.__abstractmethods__)
    ['schedule']
    """

    @abstractmethod
    def schedule(self, boundaries: Sequence[float], fps: int) -> list[Slot]:
        """One `Slot` per pair of neighbouring boundaries; the first starts at 0, each has at least one frame; `SceneError` otherwise."""
