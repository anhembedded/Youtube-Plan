"""Contract for cutting a drawn path by the share of its length (VK-131, D-199 section 3.4)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence

from ..models.trim_range import TrimRange

__all__ = ["PathTrimmer", "TrimSchedule"]

Point = tuple[float, float]


class PathTrimmer(ABC):
    """Measures a path and returns the part of it that a `TrimRange` shows.

    >>> PathTrimmer.length.__name__
    'length'
    """

    @abstractmethod
    def length(self, points: Sequence[Point]) -> float:
        """The length of the path in pixels."""

    @abstractmethod
    def trim(self, points: Sequence[Point], share: TrimRange) -> list[Point]:
        """The piece of the path inside `share`; empty when nothing shows."""

    @abstractmethod
    def outline(self, kind: str, box: tuple[float, float, float, float]) -> list[Point]:
        """The closed or open path a shape `kind` ("box", "circle", "underline", "arrow") draws in `box`."""


class TrimSchedule(ABC):
    """Says which share of a path shows at scene second `t`.

    >>> TrimSchedule.range_at.__name__
    'range_at'
    """

    @abstractmethod
    def range_at(self, t: float) -> TrimRange:
        """The visible share at `t`."""
