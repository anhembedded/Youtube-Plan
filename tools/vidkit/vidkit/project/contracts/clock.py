"""The abstract clock (time is injected, never read from the environment)."""
from __future__ import annotations

from abc import ABC, abstractmethod

__all__ = ["Clock"]


class Clock(ABC):
    """Gives the current time as text.

    >>> sorted(Clock.__abstractmethods__)
    ['now_iso']
    """

    @abstractmethod
    def now_iso(self) -> str:
        """An ISO 8601 UTC time such as `2026-11-11T12:00:00Z`."""
