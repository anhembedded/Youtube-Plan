"""The reporter that prints timestamped plain lines to the terminal."""
from __future__ import annotations

import sys
import time
from typing import IO

from vidkit.core import Reporter

__all__ = ["ConsoleReporter", "format_stamp"]


def format_stamp(started: float, now_monotonic: float | None = None) -> str:
    """Return a wall-clock + elapsed prefix ``[HH:MM:SS +mm:ss]``.

    >>> len(format_stamp(time.monotonic()))
    17
    """
    elapsed = max(0, int((time.monotonic() if now_monotonic is None else now_monotonic) - started))
    mins, secs = divmod(elapsed, 60)
    return f"[{time.strftime('%H:%M:%S')} +{mins:02d}:{secs:02d}]"


class ConsoleReporter(Reporter):
    """Prints timestamped lines to the terminal; only `project` prints (code rules 5).

    >>> ConsoleReporter().info.__name__
    'info'
    """

    def __init__(self, stream: IO[str] | None = None, err_stream: IO[str] | None = None, *, progress_interval: float = 0.5) -> None:
        self._out = stream if stream is not None else sys.stdout
        self._err = err_stream if err_stream is not None else sys.stderr
        self._started = time.monotonic()
        self._progress_interval = progress_interval
        self._last_progress: dict[str, float] = {}

    def _emit(self, message: str, stream: IO[str]) -> None:
        print(f"{format_stamp(self._started)} {message}", file=stream, flush=True)

    def info(self, message: str) -> None:
        self._emit(message, self._out)

    def warn(self, message: str) -> None:
        body = message[len("WARNING:"):].lstrip() if message.startswith("WARNING:") else message
        self._emit("WARNING: " + body, self._err)

    def error(self, message: str) -> None:
        body = message[len("ERROR:"):].lstrip() if message.startswith("ERROR:") else message
        self._emit("ERROR: " + body, self._err)

    def phase_start(self, name: str, detail: str = "") -> None:
        suffix = f": {detail}" if detail else ""
        self.info(f"phase {name} start{suffix}")

    def phase_end(self, name: str, seconds: float, detail: str = "") -> None:
        suffix = f" ({detail})" if detail else ""
        self.info(f"phase {name}: {seconds:.2f} s{suffix}")

    def progress(self, label: str, done: float, total: float | None = None, detail: str = "") -> None:
        now = time.monotonic()
        finished = total is not None and done >= total
        last = self._last_progress.get(label, -self._progress_interval)
        if not finished and (now - last) < self._progress_interval:
            return
        self._last_progress[label] = now
        if finished:
            self._last_progress.pop(label, None)
        extra = f" ({detail})" if detail else ""
        if total and total > 0:
            pct = min(100.0, max(0.0, 100.0 * done / total))
            extra = "" if detail == f"{done:.1f}/{total:.1f} s" else extra
            self._emit(f"{label}: {done:.1f}/{total:.1f} ({pct:.0f}%){extra}", self._err)
        else:
            self._emit(f"{label}: {done:.1f}{extra}", self._err)
