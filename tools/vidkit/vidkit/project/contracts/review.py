"""Abstract contract for video review operations (EPIC-016C)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models.options import ReviewOptions, ReviewResult

__all__ = ["VideoReviewer"]


class VideoReviewer(ABC):
    """Run probe, audio/video checks, table formatting, and contact sheets."""

    @abstractmethod
    def review(self, options: ReviewOptions) -> ReviewResult:
        """Execute review and return structured findings and measurements."""
