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

    def __iter__(self):
        yield self.start
        yield self.end

    def __getitem__(self, index: int) -> float:
        if index == 0:
            return self.start
        if index == 1:
            return self.end
        raise IndexError("Span index out of range")

    @classmethod
    def from_value(cls, value: Span | tuple[float, float]) -> Span:
        """Converts a `(start, end)` pair or existing `Span` into a `Span`."""
        return value if isinstance(value, cls) else cls(value[0], value[1])
