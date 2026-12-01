"""Runs a tool as a subprocess (D-191 3.6, VK-111)."""
from __future__ import annotations

import shutil
import subprocess
from collections.abc import Sequence

from ..contracts.environment import ToolRunner

__all__ = ["SubprocessToolRunner"]


class SubprocessToolRunner(ToolRunner):
    """The first line of what the tool prints (to the output, or to the error output when it prints nothing there); `None` when the tool is not on the path, fails to start or does not answer in `timeout` seconds.

    >>> SubprocessToolRunner().run(["a-tool-that-does-not-exist-vidkit"]) is None
    True
    """

    def __init__(self, timeout: float = 30.0) -> None:
        self._timeout = timeout

    def run(self, command: Sequence[str]) -> tuple[int, str] | None:
        exe = shutil.which(command[0])
        if exe is None:
            return None
        try:
            done = subprocess.run([exe, *command[1:]], capture_output=True, text=True, timeout=self._timeout, errors="replace")
        except (OSError, subprocess.SubprocessError):
            return None
        text = (done.stdout or done.stderr or "").strip()
        return done.returncode, text.splitlines()[0] if text else ""
