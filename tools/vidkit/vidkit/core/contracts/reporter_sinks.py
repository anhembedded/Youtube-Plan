"""Segregated logging/reporting protocols so sinks implement only what they need (EPIC-058)."""
from __future__ import annotations

from typing import Protocol, runtime_checkable

__all__ = ["MessageSink", "PhaseObserver", "ProgressObserver", "StructuredRecorder"]


@runtime_checkable
class MessageSink(Protocol):
    """Receives plain text messages by severity."""

    def info(self, message: str) -> None: ...
    def warn(self, message: str) -> None: ...
    def error(self, message: str) -> None: ...


@runtime_checkable
class PhaseObserver(Protocol):
    """Receives phase start/end lifecycle events."""

    def phase_start(self, name: str, detail: str = "") -> None: ...
    def phase_end(self, name: str, seconds: float, detail: str = "") -> None: ...


@runtime_checkable
class ProgressObserver(Protocol):
    """Receives incremental progress updates for long-running operations."""

    def progress(self, label: str, done: float, total: float | None = None, detail: str = "") -> None: ...


@runtime_checkable
class StructuredRecorder(Protocol):
    """Receives structured records for machine-readable outputs (e.g. ``--json``)."""

    def record_finding(self, code: str, severity: str, message: str, scene: str | None = None, second: float | None = None, file: str | None = None, fix: str | None = None, pointer: str | None = None) -> None: ...
    def record_data(self, key: str, value: object) -> None: ...
    def record_row(self, row_id: str, check: str, value: str, verdict: str) -> None: ...
    def record_output(self, kind: str, path: object) -> None: ...
    def record_error(self, message: str, file: str | None = None, scene: str | None = None, second: float | None = None, fix: str | None = None, pointer: str | None = None) -> None: ...
