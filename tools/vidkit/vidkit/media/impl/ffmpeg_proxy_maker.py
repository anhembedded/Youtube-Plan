"""A footage proxy made with ffmpeg: a low-height all-intra H.264 file without sound (VK-140, D-199 section 3.13)."""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from vidkit.core import VidkitError

from ..contracts.proxy_maker import ProxyMaker
from ..models.errors import ToolNotFound
from .ffmpeg_args import ffmpeg_base_args

__all__ = ["FfmpegProxyMaker"]


class FfmpegProxyMaker(ProxyMaker):
    """`ffmpeg -vf scale=-2:H -c:v libx264 -g 1 -an`; made once, kept while it is newer than the footage.

    >>> FfmpegProxyMaker().executable
    'ffmpeg'
    """

    def __init__(self, ffmpeg: str = "ffmpeg") -> None:
        self.executable = ffmpeg

    def make(self, source: Path, out: Path, height: int) -> bool:
        if height < 16 or height % 2:
            raise VidkitError(f"a proxy height of {height} is not an even number of at least 16", fix="pass an even `--height`, for example 270")
        if not source.is_file():
            raise VidkitError(f"footage file missing: {source}", file=str(source), fix="check the path of the clip")
        if out.is_file() and out.stat().st_mtime >= source.stat().st_mtime:
            return False
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg and make sure `ffmpeg` runs in a terminal")
        out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [*ffmpeg_base_args(exe, loglevel="error"), "-i", source.as_posix(), "-vf", f"scale=-2:{height}", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "28", "-g", "1", out.as_posix()]
        run = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if run.returncode != 0:
            out.unlink(missing_ok=True)
            raise VidkitError("ffmpeg could not make the proxy: " + run.stderr.strip()[:300], file=str(source), fix="check that the file is a video ffmpeg can read")
        return True
