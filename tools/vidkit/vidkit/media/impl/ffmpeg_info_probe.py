"""Reads file facts from `ffmpeg -i` when ffprobe is not installed (some Windows builds ship ffmpeg alone)."""
from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

from vidkit.core import MediaFacts
from vidkit.qa import MediaProbe

from ..models.errors import MediaError, ToolNotFound

__all__ = ["FfmpegInfoProbe"]


class FfmpegInfoProbe(MediaProbe):
    """Parses the banner that `ffmpeg -i <file>` prints to stderr.

    >>> text = "Duration: 00:00:02.00, start: 0\\n  Stream #0:0: Video: h264, yuv420p(tv), 1080x1920, 30 fps, 30 tbr\\n  Stream #0:1: Audio: aac"
    >>> FfmpegInfoProbe.parse(text, "a.mp4").duration
    2.0
    """

    def __init__(self, ffmpeg: str = "ffmpeg") -> None:
        self.executable = ffmpeg

    @staticmethod
    def parse(text: str, file: str) -> MediaFacts:
        dur = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", text)
        video = [m for m in re.finditer(r"Stream #\d+:\d+[^\n]*?: Video:([^\n]*)", text)]
        audio = re.findall(r"Stream #\d+:\d+[^\n]*?: Audio:", text)
        if not dur or not video:
            raise MediaError("ffmpeg found no video stream or duration in the file", file=file, fix="check that the file is a complete video")
        line = video[0].group(1)
        size = re.search(r"\b(\d{2,5})x(\d{2,5})\b", line)
        fps = re.search(r"(\d+(?:\.\d+)?) fps", line) or re.search(r"(\d+(?:\.\d+)?) tbr", line)
        if not size or not fps:
            raise MediaError("ffmpeg gave no frame size or rate for the video", file=file, fix="check that the file is a complete video")
        h, m, s = int(dur.group(1)), int(dur.group(2)), float(dur.group(3))
        return MediaFacts(int(size.group(1)), int(size.group(2)), float(fps.group(1)), h * 3600 + m * 60 + s, len(video), len(audio))

    def facts(self, path: Path) -> MediaFacts:
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg")
        run = subprocess.run([exe, "-hide_banner", "-i", str(path)], capture_output=True, text=True, errors="replace")
        return self.parse(run.stderr, str(path))
