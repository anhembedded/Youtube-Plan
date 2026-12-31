"""Reads the length of a sound file with ffprobe (VK-167)."""
from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

from vidkit.core import MediaFacts
from vidkit.qa import MediaProbe

from ..models.errors import MediaError, ToolNotFound
from .ffmpeg_args import ffprobe_base_args

__all__ = ["FfprobeAudioProbe"]


class FfprobeAudioProbe(MediaProbe):
    """Asks ffprobe for the duration of a sound file; the facts have no picture (size 0 x 0, no video stream).

    >>> FfprobeAudioProbe(ffprobe="ffprobe").executable
    'ffprobe'
    """

    def __init__(self, ffprobe: str = "ffprobe") -> None:
        self.executable = ffprobe

    def facts(self, path: Path) -> MediaFacts:
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffprobe was not found on PATH", fix="install ffmpeg (it includes ffprobe)")
        run = subprocess.run([*ffprobe_base_args(exe), "-print_format", "json", "-show_format", "-show_streams", str(path)], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
        if run.returncode != 0:
            raise MediaError("ffprobe failed: " + run.stderr.strip(), file=str(path), fix="check that the file is a sound file")
        data = json.loads(run.stdout)
        audio = [s for s in data.get("streams", []) if s.get("codec_type") == "audio"]
        try:
            if not audio:
                raise MediaError("the file has no audio stream", file=str(path), fix="give the path of a sound file")
            return MediaFacts(0, 0, 0.0, float(data["format"]["duration"]), 0, len(audio), data["format"].get("format_name", ""))
        except (KeyError, ValueError) as e:
            raise MediaError(f"ffprobe gave no duration ({e!r})", file=str(path), fix="check that the sound file is complete") from e
