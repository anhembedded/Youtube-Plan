"""Fan-out CompositeReporter and phase context manager (EPIC-058)."""
from __future__ import annotations

import contextlib
from collections.abc import Iterator

from vidkit.core import Reporter

__all__ = ["CompositeReporter", "reporter_phase"]


class CompositeReporter(Reporter):
    """Broadcasts every Reporter event to multiple sinks (e.g. Rich console + file log + WebSocket).

    >>> CompositeReporter().info("noop")
    """

    def __init__(self, *sinks: Reporter) -> None:
        self._sinks = tuple(sinks)

    def info(self, message: str) -> None:
        for sink in self._sinks:
            sink.info(message)

    def warn(self, message: str) -> None:
        for sink in self._sinks:
            sink.warn(message)

    def error(self, message: str) -> None:
        for sink in self._sinks:
            sink.error(message)

    def phase_start(self, name: str, detail: str = "") -> None:
        for sink in self._sinks:
            sink.phase_start(name, detail)

    def phase_end(self, name: str, seconds: float, detail: str = "") -> None:
        for sink in self._sinks:
            sink.phase_end(name, seconds, detail)

    def progress(self, label: str, done: float, total: float | None = None, detail: str = "") -> None:
        for sink in self._sinks:
            sink.progress(label, done, total, detail)

    def record_finding(self, code: str, severity: str, message: str, scene: str | None = None, second: float | None = None, file: str | None = None, fix: str | None = None, pointer: str | None = None) -> None:
        for sink in self._sinks:
            sink.record_finding(code, severity, message, scene, second, file, fix, pointer)

    def record_data(self, key: str, value: object) -> None:
        for sink in self._sinks:
            sink.record_data(key, value)

    def record_row(self, row_id: str, check: str, value: str, verdict: str) -> None:
        for sink in self._sinks:
            sink.record_row(row_id, check, value, verdict)

    def record_output(self, kind: str, path: object) -> None:
        for sink in self._sinks:
            sink.record_output(kind, path)

    def record_error(self, message: str, file: str | None = None, scene: str | None = None, second: float | None = None, fix: str | None = None, pointer: str | None = None) -> None:
        for sink in self._sinks:
            sink.record_error(message, file, scene, second, fix, pointer)


@contextlib.contextmanager
def reporter_phase(reporter: Reporter, phases: dict[str, float] | None, name: str, watch, detail: str = "") -> Iterator[None]:
    """Emit ``phase_start`` / ``phase_end`` around a block and record its elapsed seconds."""
    reporter.phase_start(name, detail)
    started = watch.seconds()
    try:
        yield
    finally:
        elapsed = watch.seconds() - started
        reporter.phase_end(name, elapsed)
        if phases is not None:
            phases[name] = elapsed
