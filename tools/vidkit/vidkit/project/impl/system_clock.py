"""The real clock and console reporter."""
from __future__ import annotations

import sys
from datetime import datetime, timezone

from vidkit.core import Reporter

from ..contracts.clock import Clock

__all__ = ["ConsoleReporter", "SystemClock"]


class SystemClock(Clock):
    """UTC now.

    >>> SystemClock().now_iso().endswith("Z")
    True
    """

    def now_iso(self) -> str:
        return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class ConsoleReporter(Reporter):
    """Prints to the terminal; only `project` prints (code rules 5).

    >>> ConsoleReporter().info.__name__
    'info'
    """

    def info(self, message: str) -> None:
        print(message, flush=True)

    def warn(self, message: str) -> None:
        print("WARNING: " + message, file=sys.stderr, flush=True)
