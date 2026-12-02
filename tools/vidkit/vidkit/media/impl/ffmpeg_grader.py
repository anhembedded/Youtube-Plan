"""Ffmpeg colour grading adapter implementing `render.ColourGrader` (VK-116)."""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from vidkit.core import VidkitError
from vidkit.render import ColourGrader

__all__ = ["FfmpegGrader"]


class FfmpegGrader(ColourGrader):
    """Applies `lut3d` or `eq`/`colorbalance` via `ffmpeg`.

    >>> FfmpegGrader.grade_video.__name__
    'grade_video'
    """

    def __init__(self, ffmpeg: str = "ffmpeg") -> None:
        self._ffmpeg = ffmpeg

    def grade_video(self, src: Path, dst: Path, look: str,
                    lut_path: Path | None = None, temp: float = 0.0, contrast: float = 1.0) -> None:
        """Apply LUT or colour balance to `src` and write `dst`."""
        if look == "none" or (lut_path is None and temp == 0.0 and contrast == 1.0):
            shutil.copy2(src, dst)
            return
        if lut_path is not None:
            if not lut_path.is_file():
                raise VidkitError(f"LUT file not found: {lut_path}", file=str(lut_path), fix="provide a valid .cube LUT file")
            vf = f"lut3d=file='{lut_path.as_posix()}'"
        else:
            vf = f"eq=contrast={contrast:.3f},colorbalance=rs={temp:.3f}:bs={-temp:.3f}"
        cmd = [self._ffmpeg, "-y", "-i", str(src), "-vf", vf, "-c:a", "copy", str(dst)]
        res = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if res.returncode != 0:
            raise VidkitError(f"ffmpeg colour grade failed: {res.stderr.strip()[:200]}", file=str(src), fix="check LUT or ffmpeg filters")
