"""A time interval in scene time (CONTRACTS section 1.1)."""
from __future__ import annotations

from dataclasses import dataclass

from .errors import VidkitError

__all__ = ["Span"]


@dataclass(frozen=True)
class Span:
    """The half-open interval `start <= t < end`, in seconds of scene time.

    >>> s = Span(0.5, 2.0)
    >>> (s.duration, s.contains(0.5), s.contains(2.0))
    (1.5, True, False)
    """
    start: float
    end: float

    def __post_init__(self) -> None:
        if not self.start < self.end:
            raise VidkitError(f"span {self.start} to {self.end} is empty", fix="give a start before the end (check the subtitle marks it came from)")

    @property
    def duration(self) -> float:
        return self.end - self.start

    def contains(self, t: float) -> bool:
        return self.start <= t < self.end
