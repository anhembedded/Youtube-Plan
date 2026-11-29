"""The step that makes motion clips ready before frames are drawn (VK-95)."""
from __future__ import annotations

from abc import ABC, abstractmethod

__all__ = ["MotionPreparer"]


class MotionPreparer(ABC):
    """Renders, one after another and before the frame workers start, every motion clip the frames will need, then trims the motion cache.

    >>> sorted(MotionPreparer.__abstractmethods__)
    ['prepare']
    """

    @abstractmethod
    def prepare(self, built, max_bytes: int | None, windows: tuple[tuple[float, float], ...] | None = None) -> int:
        """Prepare the clips of the layers of `built.scene` shown inside any of `windows` (video seconds; None: all) and trim `built.motion_cache` to `max_bytes`
        (None: trim nothing), keeping what was prepared. Return how many cache folders the frames depend on."""
