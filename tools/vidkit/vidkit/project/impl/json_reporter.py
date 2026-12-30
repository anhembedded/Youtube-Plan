"""The reporter that collects structured results and emits one JSON envelope (D-179)."""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path
from typing import IO

from vidkit.core import Reporter

from .console_reporter import format_stamp

__all__ = ["JsonReporter"]


class JsonReporter(Reporter):
    """Collects messages, findings, rows, outputs and errors for `--json` while mirroring text progress to stderr.

    >>> JsonReporter().envelope("video-check", 0)["status"]
    'ok'
    """

    ENVELOPE_KEYS = frozenset({"vidkit", "command", "status", "exit_code", "error", "findings", "rows", "outputs", "messages"})

    def __init__(self, err_stream: IO[str] | None = None) -> None:
        self._messages: list[dict[str, object]] = []
        self._findings: list[dict[str, object]] = []
        self._rows: list[dict[str, str]] = []
        self._outputs: list[dict[str, str]] = []
        self._error: dict[str, object] | None = None
        self._data: dict[str, object] = {}
        self._started = time.monotonic()
        self._err = err_stream

    def _record_message(self, level: str, message: str, **extra: object) -> None:
        now = time.monotonic()
        entry: dict[str, object] = {
            "level": level, "text": message,
            "ts": time.strftime("%H:%M:%S"),
            "elapsed_s": round(max(0.0, now - self._started), 2),
        }
        entry.update(extra)
        self._messages.append(entry)
        stream = self._err if self._err is not None else sys.stderr
        print(f"{format_stamp(self._started, now)} {message}", file=stream, flush=True)

    def info(self, message: str) -> None:
        """Record an info line and mirror it to stderr."""
        self._record_message("info", message)

    def warn(self, message: str) -> None:
        """Record a warning line and mirror it to stderr."""
        self._record_message("warn", message)

    def error(self, message: str) -> None:
        """Record an error line and mirror it to stderr."""
        self._record_message("error", message)

    def phase_start(self, name: str, detail: str = "") -> None:
        """Record a structured phase start event."""
        suffix = f": {detail}" if detail else ""
        self._record_message("info", f"phase {name} start{suffix}", phase=name, event="start", detail=detail)

    def phase_end(self, name: str, seconds: float, detail: str = "") -> None:
        """Record a structured phase end event."""
        suffix = f" ({detail})" if detail else ""
        self._record_message("info", f"phase {name}: {seconds:.2f} s{suffix}", phase=name, event="end", seconds=round(seconds, 4), detail=detail)

    def record_finding(self, code: str, severity: str, message: str, scene: str | None = None, second: float | None = None, file: str | None = None, fix: str | None = None, pointer: str | None = None) -> None:
        """Store one structured lint or check finding."""
        self._findings.append({"code": code, "severity": severity, "message": message, "scene": scene, "second": second, "file": file, "fix": fix, "pointer": pointer})

    def record_data(self, key: str, value: object) -> None:
        """Store a result under its own envelope key; a key the envelope already owns is a `ValueError` (D-191 3.2a).

        >>> j = JsonReporter(); j.record_data("frames", []); j.envelope("video-frame", 0)["frames"]
        []
        """
        if key in self.ENVELOPE_KEYS:
            raise ValueError(f"{key!r} is a key of the envelope itself; give the data another key")
        self._data[key] = value

    def record_row(self, row_id: str, check: str, value: str, verdict: str) -> None:
        """Store one structured review row; a row already stored under the same id is replaced (a later step measured it again)."""
        self._rows = [r for r in self._rows if r["id"] != row_id]
        self._rows.append({"id": row_id, "check": check, "value": value, "verdict": verdict})

    def record_output(self, kind: str, path: object) -> None:
        """Store one generated output artifact with an absolute POSIX path."""
        self._outputs.append({"kind": kind, "path": Path(str(path)).resolve().as_posix()})

    def record_error(self, message: str, file: str | None = None, scene: str | None = None, second: float | None = None, fix: str | None = None, pointer: str | None = None) -> None:
        """Store the structured error that stopped the command."""
        self._error = {"message": message, "file": file, "scene": scene, "second": second, "fix": fix, "pointer": pointer}

    def envelope(self, command: str, exit_code: int) -> dict[str, object]:
        """Build the schema-1 JSON envelope for `command` and `exit_code`."""
        if self._error is not None:
            status = "error"
        elif any(r["verdict"] == "FLAG" for r in self._rows) or any(f["severity"] == "error" for f in self._findings) or exit_code != 0:
            status = "flag"
        else:
            status = "ok"
        return {
            "vidkit": 1,
            "command": command,
            "status": status,
            "exit_code": exit_code,
            "error": self._error,
            "findings": list(self._findings),
            "rows": list(self._rows),
            "outputs": list(self._outputs),
            "messages": list(self._messages),
            **self._data,
        }

    def emit(self, stream: IO[str], command: str, exit_code: int) -> None:
        """Write the JSON envelope as one line to `stream` and flush."""
        stream.write(json.dumps(self.envelope(command, exit_code), ensure_ascii=False) + "\n")
        stream.flush()
