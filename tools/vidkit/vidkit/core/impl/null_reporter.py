"""Zero-state picklable no-op Reporter for worker processes and silent runs."""
from __future__ import annotations

from ..contracts.reporter import Reporter

__all__ = ["NullReporter"]


class NullReporter(Reporter):
    """Concrete Reporter that discards every message; holds no stream handles so it pickles cleanly.

    >>> NullReporter().info("ignored")
    """

    def info(self, message: str) -> None:
        return None

    def warn(self, message: str) -> None:
        return None

    def error(self, message: str) -> None:
        return None
