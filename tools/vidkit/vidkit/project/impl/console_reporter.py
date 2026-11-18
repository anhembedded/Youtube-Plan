"""The reporter that prints to the terminal."""
from __future__ import annotations

import sys

from vidkit.core import Reporter

__all__ = ["ConsoleReporter"]


class ConsoleReporter(Reporter):
    """Prints to the terminal; only `project` prints (code rules 5).

    >>> ConsoleReporter().info.__name__
    'info'
    """

    def info(self, message: str) -> None:
        print(message, flush=True)

    def warn(self, message: str) -> None:
        print("WARNING: " + message, file=sys.stderr, flush=True)

    def error(self, message: str) -> None:
        print(message, file=sys.stderr, flush=True)
