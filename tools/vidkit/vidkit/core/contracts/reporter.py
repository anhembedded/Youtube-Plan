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

    def record_finding(self, code: str, severity: str, message: str, scene: str | None = None, second: float | None = None, file: str | None = None, fix: str | None = None, pointer: str | None = None) -> None:
        """Structured copy for `--json` (D-179); the default keeps nothing. `pointer` is `"<file>#<JSON Pointer>"` of the scene-file item at fault (D-191 3.2a)."""
        return None

    def record_data(self, key: str, value: object) -> None:
        """Structured result under a key of its own in the `--json` envelope (D-191 3.2a, VK-106); the default keeps nothing.

        >>> Reporter.record_data.__name__
        'record_data'
        """
        return None

    def record_row(self, row_id: str, check: str, value: str, verdict: str) -> None:
        """Structured copy for `--json` (D-179); the default keeps nothing."""
        return None

    def record_output(self, kind: str, path: object) -> None:
        """Structured copy for `--json` (D-179); the default keeps nothing."""
        return None

    def record_error(self, message: str, file: str | None = None, scene: str | None = None, second: float | None = None, fix: str | None = None, pointer: str | None = None) -> None:
        """Structured copy for `--json` (D-179, D-196); the default keeps nothing."""
        return None
