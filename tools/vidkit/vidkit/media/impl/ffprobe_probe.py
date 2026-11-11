"""Reads file facts with ffprobe."""
from __future__ import annotations

import json
import shutil
import subprocess
from fractions import Fraction
from pathlib import Path

from vidkit.core import MediaFacts
from vidkit.qa import MediaProbe

from ..models.errors import MediaError, ToolNotFound

__all__ = ["FfprobeProbe"]


class FfprobeProbe(MediaProbe):
    """Asks ffprobe for the streams and the duration.

    >>> FfprobeProbe(ffprobe="ffprobe").executable
    'ffprobe'
    """

    def __init__(self, ffprobe: str = "ffprobe") -> None:
        self.executable = ffprobe

    def facts(self, path: Path) -> MediaFacts:
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffprobe was not found on PATH", fix="install ffmpeg (it includes ffprobe)")
        run = subprocess.run([exe, "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)], capture_output=True, text=True)
        if run.returncode != 0:
            raise MediaError("ffprobe failed: " + run.stderr.strip(), file=str(path), fix="check that the file is a video")
        data = json.loads(run.stdout)
        video = [s for s in data["streams"] if s["codec_type"] == "video"]
        audio = [s for s in data["streams"] if s["codec_type"] == "audio"]
        if not video:
            raise MediaError("the file has no video stream", file=str(path))
        v = video[0]
        try:
            return MediaFacts(int(v["width"]), int(v["height"]), float(Fraction(v["r_frame_rate"])), float(data["format"]["duration"]),
                              len(video), len(audio))
        except (KeyError, ValueError, ZeroDivisionError) as e:
            raise MediaError(f"ffprobe gave unusable facts ({e!r})", file=str(path), fix="check that the file is a complete video") from e
