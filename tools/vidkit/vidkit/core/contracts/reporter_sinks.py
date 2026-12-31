"""Segregated logging/reporting abstract contracts so sinks implement only what they need (EPIC-058)."""
from __future__ import annotations

from abc import ABC, abstractmethod

__all__ = ["MessageSink", "PhaseObserver", "ProgressObserver", "StructuredRecorder"]


class MessageSink(ABC):
    """Receives plain text messages by severity.

    >>> sorted(MessageSink.__abstractmethods__)
    ['error', 'info', 'warn']
    """

    @abstractmethod
    def info(self, message: str) -> None:
        """Emit an informational line."""

    @abstractmethod
    def warn(self, message: str) -> None:
        """Emit a warning line."""

    @abstractmethod
    def error(self, message: str) -> None:
        """Emit an error line."""


class PhaseObserver(ABC):
    """Receives phase start/end lifecycle events.

    >>> sorted(PhaseObserver.__abstractmethods__)
    ['phase_end', 'phase_start']
    """

    @abstractmethod
    def phase_start(self, name: str, detail: str = "") -> None:
        """Mark the start of a named phase."""

    @abstractmethod
    def phase_end(self, name: str, seconds: float, detail: str = "") -> None:
        """Mark the end of a named phase with elapsed seconds."""


class ProgressObserver(ABC):
    """Receives incremental progress updates for long-running operations.

    >>> sorted(ProgressObserver.__abstractmethods__)
    ['progress']
    """

    @abstractmethod
    def progress(self, label: str, done: float, total: float | None = None, detail: str = "") -> None:
        """Report incremental progress for a running operation."""


class StructuredRecorder(ABC):
    """Receives structured records for machine-readable outputs (e.g. ``--json``).

    >>> len(StructuredRecorder.__abstractmethods__)
    5
    """

    @abstractmethod
    def record_finding(self, code: str, severity: str, message: str, scene: str | None = None, second: float | None = None, file: str | None = None, fix: str | None = None, pointer: str | None = None) -> None:
        """Record a lint or QA finding."""

    @abstractmethod
    def record_data(self, key: str, value: object) -> None:
        """Record structured output data under ``key``."""

    @abstractmethod
    def record_row(self, row_id: str, check: str, value: str, verdict: str) -> None:
        """Record one review table row."""

    @abstractmethod
    def record_output(self, kind: str, path: object) -> None:
        """Record one output artifact path."""

    @abstractmethod
    def record_error(self, message: str, file: str | None = None, scene: str | None = None, second: float | None = None, fix: str | None = None, pointer: str | None = None) -> None:
        """Record a command-level error."""
