"""Contract for footage stabilization and speech-synced speed adjustment (VK-122, D-197)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

__all__ = ["FootageFilter"]


class FootageFilter(ABC):
    """Stabilizes and/or retimes a video clip to match speech duration.

    >>> FootageFilter.fit_speed.__name__
    'fit_speed'
    """

    @abstractmethod
    def fit_speed(self, clip_duration_s: float, target_duration_s: float) -> float:
        """Return positive speed multiplier to fit `clip_duration_s` into `target_duration_s`."""

    @abstractmethod
    def process(self, src: Path, dst: Path, speed: float = 1.0,
                stabilize: bool = False, shakiness: int = 5, smoothing: int = 10) -> None:
        """Write stabilized/retimed clip from `src` to `dst`."""
