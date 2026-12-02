"""Ffmpeg footage stabilization & speed adapter implementing `render.FootageFilter` (VK-122)."""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from vidkit.core import VidkitError
from vidkit.render import FootageFilter

__all__ = ["FfmpegFootageFilter"]


class FfmpegFootageFilter(FootageFilter):
    """Applies `setpts` speed and `deshake`/`vidstab` stabilization via `ffmpeg`.

    >>> FfmpegFootageFilter().fit_speed(10.0, 5.0)
    2.0
    """

    def __init__(self, ffmpeg: str = "ffmpeg") -> None:
        self._ffmpeg = ffmpeg

    def fit_speed(self, clip_duration_s: float, target_duration_s: float) -> float:
        if clip_duration_s <= 0 or target_duration_s <= 0:
            raise VidkitError("durations must be > 0", fix="provide positive clip and target durations")
        return round(clip_duration_s / target_duration_s, 4)

    def process(self, src: Path, dst: Path, speed: float = 1.0,
                stabilize: bool = False, shakiness: int = 5, smoothing: int = 10) -> None:
        if speed <= 0:
            raise VidkitError(f"speed must be > 0, got {speed}", file=str(src), fix="set speed > 0")
        if not src.is_file():
            raise VidkitError(f"footage file missing: {src}", file=str(src), fix="check clip path")
        if not stabilize and speed == 1.0:
            shutil.copy2(src, dst)
            return
        filters = []
        if stabilize:
            filters.append("deshake")
        if speed != 1.0:
            filters.append(f"setpts={1.0 / speed:.4f}*PTS")
        cmd = [self._ffmpeg, "-y", "-i", str(src), "-vf", ",".join(filters), "-an", str(dst)]
        res = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if res.returncode != 0:
            raise VidkitError(f"ffmpeg footage filter failed: {res.stderr.strip()[:200]}", file=str(src), fix="check footage file and ffmpeg")
