"""The system stopwatch."""
from __future__ import annotations

import time

from ..contracts.stopwatch import Stopwatch

__all__ = ["MonotonicStopwatch"]


class MonotonicStopwatch(Stopwatch):
    """Reads `time.perf_counter`.

    >>> w = MonotonicStopwatch(); w.seconds() <= w.seconds()
    True
    """

    def seconds(self) -> float:
        return time.perf_counter()
