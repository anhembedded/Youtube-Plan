"""Shared FFmpeg ``-progress pipe:1`` runner and parser (EPIC-058)."""
from __future__ import annotations

import subprocess
import threading
from collections.abc import Callable

__all__ = ["parse_out_time_us", "run_ffmpeg_with_progress"]

ProgressCallback = Callable[[float, float, str], None]


def parse_out_time_us(line: str) -> float | None:
    """Parse an FFmpeg ``-progress pipe:1`` ``out_time_us=<n>`` line into seconds.

    >>> parse_out_time_us("out_time_us=2500000")
    2.5
    """
    text = line.strip()
    if not text.startswith("out_time_us="):
        return None
    raw = text.split("=", 1)[1]
    if not (raw.isascii() and raw.isdigit()):
        return None
    return int(raw) / 1_000_000.0


def run_ffmpeg_with_progress(
    cmd: list[str],
    total_seconds: float,
    on_progress: ProgressCallback,
    *,
    cwd: str | None = None,
    min_interval: float = 0.5,
) -> subprocess.CompletedProcess[str]:
    """Run an FFmpeg command streaming ``out_time_us`` to ``on_progress`` while draining stderr safely.

    >>> run_ffmpeg_with_progress.__name__
    'run_ffmpeg_with_progress'
    """
    full = [cmd[0], "-nostats", "-progress", "pipe:1", *cmd[1:]]
    proc = subprocess.Popen(full, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            text=True, encoding="utf-8", errors="replace", bufsize=1)
    err_lines: list[str] = []
    drain = threading.Thread(target=lambda: err_lines.extend(proc.stderr or ()), daemon=True)
    drain.start()
    last_reported = -min_interval
    try:
        for line in proc.stdout or ():
            cur = parse_out_time_us(line)
            if cur is not None and total_seconds > 0 and (cur - last_reported >= min_interval or cur >= total_seconds):
                last_reported = cur
                clamped = min(cur, total_seconds)
                on_progress(clamped, total_seconds, f"{clamped:.1f}/{total_seconds:.1f} s")
        rc = proc.wait()
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.wait(timeout=5.0)
        if proc.stdout is not None:
            proc.stdout.close()
        drain.join(timeout=2.0)
        if proc.stderr is not None:
            proc.stderr.close()
    return subprocess.CompletedProcess(full, rc, "", "".join(err_lines))
