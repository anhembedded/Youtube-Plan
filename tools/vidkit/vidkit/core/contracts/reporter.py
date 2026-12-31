"""The abstract place progress and findings go; library code never prints."""
from __future__ import annotations

from abc import abstractmethod

from .reporter_sinks import MessageSink, PhaseObserver, ProgressObserver, StructuredRecorder

__all__ = ["Reporter"]


class Reporter(MessageSink, PhaseObserver, ProgressObserver, StructuredRecorder):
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

    def phase_start(self, name: str, detail: str = "") -> None:
        """Mark the start of a long-running phase (EPIC-058)."""
        suffix = f": {detail}" if detail else ""
        self.info(f"phase {name} start{suffix}")

    def phase_end(self, name: str, seconds: float, detail: str = "") -> None:
        """Mark the end of a long-running phase with elapsed seconds (EPIC-058)."""
        suffix = f" ({detail})" if detail else ""
        self.info(f"phase {name}: {seconds:.2f} s{suffix}")

    def progress(self, label: str, done: float, total: float | None = None, detail: str = "") -> None:
        """Report incremental progress for a running operation (EPIC-058)."""
        return None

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
