"""Value object: the share of a path that is drawn (VK-131, D-199 section 3.4)."""
from __future__ import annotations

from dataclasses import dataclass

from vidkit.core import VidkitError

__all__ = ["TrimRange"]


@dataclass(frozen=True)
class TrimRange:
    """The part of a path that shows, as shares of its length: `start` and `end`, both 0 to 1, start not after end.

    >>> TrimRange(0.25, 0.75).end
    0.75
    """
    start: float = 0.0
    end: float = 1.0

    def __post_init__(self) -> None:
        if not (0.0 <= self.start <= self.end <= 1.0):
            raise VidkitError(f"trim [{self.start}, {self.end}] is not inside 0..1 with start before end", fix="write `trim: [start, end]` with 0 <= start <= end <= 1")

    @property
    def is_full(self) -> bool:
        """True when the whole path shows."""
        return self.start <= 0.0 and self.end >= 1.0
