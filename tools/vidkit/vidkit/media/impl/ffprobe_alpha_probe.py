"""AlphaProbe with ffprobe (VK-140)."""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from vidkit.core import VidkitError

from ..contracts.alpha_probe import AlphaProbe
from .ffmpeg_args import ffprobe_base_args

__all__ = ["FfprobeAlphaProbe"]

_WITH_ALPHA = ("yuva", "rgba", "bgra", "argb", "abgr", "gbrap", "ya8", "ya16", "pal8")   # pixel formats that carry alpha


class FfprobeAlphaProbe(AlphaProbe):
    """Asks `ffprobe` for the `pix_fmt` of the first video stream.

    >>> FfprobeAlphaProbe(ffprobe="ffprobe").executable
    'ffprobe'
    """

    def __init__(self, ffprobe: str = "ffprobe") -> None:
        self.executable = ffprobe

    def has_alpha(self, path: Path) -> bool:
        exe = shutil.which(self.executable)
        if exe is None:
            raise VidkitError("ffprobe was not found on PATH", fix="install ffmpeg (it includes ffprobe)")
        run = subprocess.run([*ffprobe_base_args(exe), "-select_streams", "v:0", "-show_entries", "stream=pix_fmt", "-of", "default=nw=1:nk=1", str(path)], capture_output=True, text=True)
        if run.returncode != 0:
            raise VidkitError("ffprobe failed: " + run.stderr.strip(), file=str(path), fix="check that the file is a complete video")
        return run.stdout.strip().startswith(_WITH_ALPHA)
