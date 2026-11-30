"""Abstract contract for video review operations (EPIC-016C)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models.options import ReviewOptions, ReviewResult

__all__ = ["ReviewTargetResolver", "VideoReviewer"]


class VideoReviewer(ABC):
    """Run probe, audio/video checks, table formatting, and contact sheets."""

    @abstractmethod
    def review(self, options: ReviewOptions) -> ReviewResult:
        """Execute review and return structured findings and measurements."""


class ReviewTargetResolver(ABC):
    """Fills in what a review needs to know from the project a video was built from.

    >>> sorted(ReviewTargetResolver.__abstractmethods__)
    ['resolve']
    """

    @abstractmethod
    def resolve(self, options: ReviewOptions) -> ReviewOptions:
        """The options unchanged without a project; with one, with the delivery plan and the delivery SRT of that build."""
