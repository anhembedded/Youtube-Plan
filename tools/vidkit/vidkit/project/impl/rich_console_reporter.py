"""Colored Rich terminal reporter with live progress/spinner and plain fallback (EPIC-058)."""
from __future__ import annotations

import os
import sys
import time
from typing import IO

from rich.console import Console
from rich.markup import escape
from rich.progress import BarColumn, Progress, SpinnerColumn, TaskID, TextColumn, TimeElapsedColumn

from vidkit.core import Reporter

from .console_reporter import ConsoleReporter, format_stamp

__all__ = ["RichConsoleReporter", "make_terminal_reporter"]


def _force_color() -> bool:
    return bool(os.environ.get("FORCE_COLOR")) and os.environ.get("FORCE_COLOR") != "0"


def _use_rich(stream: IO[str], no_color: bool = False) -> bool:
    if no_color or os.environ.get("NO_COLOR"):
        return False
    if _force_color():
        return True
    return bool(getattr(stream, "isatty", lambda: False)())


class RichConsoleReporter(Reporter):
    """Terminal reporter powered by ``rich`` with semantic colors, timestamps and live progress bars.

    >>> RichConsoleReporter.__name__
    'RichConsoleReporter'
    """

    def __init__(self, stream: IO[str] | None = None, err_stream: IO[str] | None = None, *,
                 force_terminal: bool | None = None, color_system: str | None = "auto") -> None:
        self._out = stream if stream is not None else sys.stdout
        self._err = err_stream if err_stream is not None else sys.stderr
        self._console = Console(file=self._out, highlight=False, force_terminal=force_terminal, color_system=color_system)
        self._err_console = Console(file=self._err, highlight=False, force_terminal=force_terminal, color_system=color_system)
        self._started = time.monotonic()
        self._progress: Progress | None = None
        self._tasks: dict[str, TaskID] = {}

    def _stamp(self) -> str:
        return f"[dim]{format_stamp(self._started)}[/dim]"

    def _stop_progress(self) -> None:
        if self._progress is not None:
            self._progress.stop()
            self._progress = None
            self._tasks.clear()

    def _ensure_progress(self) -> Progress:
        if self._progress is None:
            self._progress = Progress(
                SpinnerColumn(),
                TextColumn("[bold cyan]{task.description}[/bold cyan]"),
                BarColumn(),
                TextColumn("{task.fields[detail]}"),
                TimeElapsedColumn(),
                console=self._err_console,
                transient=True,
            )
            self._progress.start()
        return self._progress

    def _style_info(self, message: str) -> str:
        escaped = escape(message)
        if message.startswith("WARNING"):
            return f"[yellow]{escaped}[/yellow]"
        if message.startswith("ERROR"):
            return f"[bold red]{escaped}[/bold red]"
        if message.startswith("phase "):
            return f"[bold green]{escaped}[/bold green]"
        return escaped

    def info(self, message: str) -> None:
        self._console.print(f"{self._stamp()} {self._style_info(message)}")

    def warn(self, message: str) -> None:
        self._stop_progress()
        body = message[len("WARNING:"):].lstrip() if message.startswith("WARNING:") else message
        self._err_console.print(f"{self._stamp()} [bold yellow]WARNING:[/bold yellow] [yellow]{escape(body)}[/yellow]")

    def error(self, message: str) -> None:
        self._stop_progress()
        body = message[len("ERROR:"):].lstrip() if message.startswith("ERROR:") else message
        self._err_console.print(f"{self._stamp()} [bold red]ERROR:[/bold red] [red]{escape(body)}[/red]")

    def phase_start(self, name: str, detail: str = "") -> None:
        suffix = f": {detail}" if detail else ""
        self._console.print(f"{self._stamp()} [bold cyan]▶ {escape(name)}[/bold cyan]{escape(suffix)}")

    def phase_end(self, name: str, seconds: float, detail: str = "") -> None:
        self._stop_progress()
        suffix = f" ({detail})" if detail else ""
        self._console.print(f"{self._stamp()} [bold green]✓ {escape(name)}: {seconds:.2f} s[/bold green]{escape(suffix)}")

    def progress(self, label: str, done: float, total: float | None = None, detail: str = "") -> None:
        prog = self._ensure_progress()
        safe_label, safe_detail = escape(label), escape(detail)
        task_id = self._tasks.get(label)
        if task_id is None:
            task_id = prog.add_task(safe_label, total=total, completed=done, detail=safe_detail)
            self._tasks[label] = task_id
        else:
            prog.update(task_id, completed=done, total=total, detail=safe_detail)
        if total is not None and done >= total:
            prog.remove_task(task_id)
            self._tasks.pop(label, None)
            if not self._tasks:
                self._stop_progress()


def make_terminal_reporter(stream: IO[str] | None = None, err_stream: IO[str] | None = None, *, no_color: bool = False) -> Reporter:
    """Return ``RichConsoleReporter`` on color-capable TTYs, else timestamped ``ConsoleReporter``.

    >>> isinstance(make_terminal_reporter(no_color=True), ConsoleReporter)
    True
    """
    out = stream if stream is not None else sys.stdout
    err = err_stream if err_stream is not None else sys.stderr
    if _use_rich(out, no_color=no_color) and _use_rich(err, no_color=no_color):
        forced = True if (not no_color and not os.environ.get("NO_COLOR") and _force_color()) else None
        color_sys = "truecolor" if forced else "auto"
        return RichConsoleReporter(stream=out, err_stream=err, force_terminal=forced, color_system=color_sys)
    return ConsoleReporter(stream=out, err_stream=err)
