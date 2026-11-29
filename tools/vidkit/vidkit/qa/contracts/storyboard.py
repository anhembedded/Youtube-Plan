"""Contract for drawing storyboard contact sheets (D-180, VK-101)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence
from pathlib import Path

__all__ = ["StoryboardSheet"]


class StoryboardSheet(ABC):
    """Draws paged contact sheets (`storyboard_01.png`...) from labelled frame images.

    >>> sorted(StoryboardSheet.__abstractmethods__)
    ['make']
    """

    @abstractmethod
    def make(self, frames: Sequence[tuple[Path, str]], out: Path, banner: str | None) -> tuple[Path, ...]:
        """Write `storyboard_01.png`... to `out` (one tile per frame) and return their paths."""
