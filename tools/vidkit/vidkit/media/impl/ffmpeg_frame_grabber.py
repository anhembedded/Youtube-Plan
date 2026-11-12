"""Takes single frames out of a video file with ffmpeg."""
from __future__ import annotations

import io
import shutil
import subprocess
from pathlib import Path

from PIL import Image

from vidkit.qa import FrameGrabber

from ..models.errors import MediaError, ToolNotFound

__all__ = ["FfmpegFrameGrabber"]


class FfmpegFrameGrabber(FrameGrabber):
    """One ffmpeg call per frame, the picture read from the pipe as PNG (no temporary file); a second past the end of the picture gives `None`.

    >>> FfmpegFrameGrabber(ffmpeg="ffmpeg").executable
    'ffmpeg'
    """

    def __init__(self, ffmpeg: str = "ffmpeg") -> None:
        self.executable = ffmpeg

    def grab(self, path: Path, second: float, width: int) -> Image.Image | None:
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg and make sure `ffmpeg` runs in a terminal")
        cmd = [exe, "-v", "error", "-ss", f"{second:.3f}", "-i", Path(path).as_posix(), "-frames:v", "1", "-vf", f"scale={width}:-2", "-f", "image2pipe", "-vcodec", "png", "-"]
        run = subprocess.run(cmd, capture_output=True)
        if run.returncode != 0:
            raise MediaError(f"ffmpeg could not take the frame at {second:g} s: " + run.stderr.decode("utf-8", "replace").strip()[-200:], file=str(path), fix="check that the file is a video")
        if not run.stdout:
            return None
        return Image.open(io.BytesIO(run.stdout)).convert("RGB")
