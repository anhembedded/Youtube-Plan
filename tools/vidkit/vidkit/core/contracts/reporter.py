"""The abstract place progress and findings go; library code never prints."""
from __future__ import annotations

from abc import ABC, abstractmethod

__all__ = ["Reporter"]


class Reporter(ABC):
    """Receives messages from any module.

    >>> sorted(Reporter.__abstractmethods__)
    ['info', 'warn']
    """

    @abstractmethod
    def info(self, message: str) -> None:
        """A progress line."""

    @abstractmethod
    def warn(self, message: str) -> None:
        """A finding the user should read."""

    def error(self, message: str) -> None:
        """An error finding or command failure."""
        self.warn(message)
