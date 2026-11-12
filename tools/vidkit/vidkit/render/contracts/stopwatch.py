"""The abstract stopwatch: elapsed time is injected, never read from the system inside logic (code rules 2.5)."""
from __future__ import annotations

from abc import ABC, abstractmethod

__all__ = ["Stopwatch"]


class Stopwatch(ABC):
    """Seconds on a clock that only goes forward.

    >>> sorted(Stopwatch.__abstractmethods__)
    ['seconds']
    """

    @abstractmethod
    def seconds(self) -> float:
        """A reading in seconds; only the difference between two readings means anything."""
