"""Contract for following a region through a clip (VK-135, D-199 section 3.8)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from ..models.track_result import TrackResult

__all__ = ["MotionTracker"]


class MotionTracker(ABC):
    """Follows the region `box` of the first frame through the clip.

    >>> MotionTracker.track.__name__
    'track'
    """

    @abstractmethod
    def track(self, clip: Path, box: tuple[int, int, int, int], start: float = 0.0, end: float | None = None) -> TrackResult:
        """Follow `box` (`x0, y0, x1, y1` in pixels of the frame at `start`) from second `start` to `end` (the clip's end when `None`); the same clip and box give the same path."""
