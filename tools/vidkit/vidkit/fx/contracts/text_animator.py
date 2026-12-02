"""Contract for named speech-synced text animations (VK-118, D-197)."""
from __future__ import annotations

from abc import ABC, abstractmethod

__all__ = ["TextAnimator"]


class TextAnimator(ABC):
    """Evaluates visible text and vertical offset for `typewriter`, `word_pop`, or `line_rise`.

    >>> TextAnimator.visible_text.__name__
    'visible_text'
    """

    @abstractmethod
    def visible_text(self, text: str, progress: float, mode: str = "word_pop") -> str:
        """Return the slice of `text` visible at normalized `progress` in `[0..1]`."""

    @abstractmethod
    def offset_y(self, progress: float, mode: str = "line_rise") -> float:
        """Return vertical offset in pixels at `progress` in `[0..1]`."""
