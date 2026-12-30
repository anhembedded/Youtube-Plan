"""CLI helpers for `--json` output mode (D-179, VK-100)."""
from __future__ import annotations

import argparse
import contextlib
import io
import os
import sys
from typing import Callable

from vidkit.core import Reporter, VidkitError

from .json_reporter import JsonReporter
from .rich_console_reporter import make_terminal_reporter

__all__ = ["add_json_argument", "make_reporter", "run_with_json"]


def add_json_argument(parser: argparse.ArgumentParser) -> None:
    """Register `--json` on a command parser.

    >>> p = argparse.ArgumentParser(); add_json_argument(p); p.parse_args(["--json"]).json
    True
    """
    parser.add_argument("--json", action="store_true", help="print one JSON object (D-179) instead of text")


def make_reporter(args: argparse.Namespace) -> Reporter:
    """Create the reporter for one CLI invocation without mutating `args`.

    >>> type(make_reporter(argparse.Namespace(json=True))).__name__
    'JsonReporter'
    """
    return JsonReporter() if getattr(args, "json", False) else make_terminal_reporter(no_color=getattr(args, "no_color", False))


def _dup_stdout_to_stderr() -> int | None:
    """Redirect OS fd 1 to fd 2 when stdout is backed by a real file descriptor."""
    try:
        sys.stdout.fileno()
        saved = os.dup(1)
        os.dup2(2, 1)
        return saved
    except (io.UnsupportedOperation, AttributeError, OSError):
        return None


def run_with_json(reporter: JsonReporter, command: str, run: Callable[[], int]) -> int:
    """Run `run()` with stdout redirected to stderr, then emit one JSON object to stdout.

    >>> run_with_json.__name__
    'run_with_json'
    """
    sys.stdout.flush()
    saved = _dup_stdout_to_stderr()
    try:
        with contextlib.redirect_stdout(sys.stderr):
            code = run()
    except VidkitError as e:
        reporter.record_error(e.message, e.file, e.scene, e.second, e.fix, getattr(e, "pointer", None))
        code = 1
    except Exception as e:
        reporter.record_error(f"{type(e).__name__}: {e}")
        code = 1
    finally:
        sys.stdout.flush()
        if saved is not None:
            os.dup2(saved, 1)
            os.close(saved)
    reporter.emit(sys.stdout, command, code)
    return code
