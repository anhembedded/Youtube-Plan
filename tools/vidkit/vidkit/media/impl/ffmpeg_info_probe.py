"""Reads file facts from `ffmpeg -i` when ffprobe is not installed (some Windows builds ship ffmpeg alone)."""
from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

from vidkit.core import MediaFacts, SubtitleStreamFacts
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
        container = re.search(r"Input #0, ([^ ]+), from", text)
        picture = FfmpegInfoProbe._stream_seconds(text[video[0].end():])
        seconds = h * 3600 + m * 60 + s if picture is None else picture
        return MediaFacts(int(size.group(1)), int(size.group(2)), float(fps.group(1)), seconds, len(video), len(audio),
                          container.group(1) if container else "", FfmpegInfoProbe._subtitles(text))

    @staticmethod
    def _stream_seconds(after: str) -> float | None:
        """The `DURATION` metadata between a stream's line and the next stream's line, in seconds; `None` when it has none."""
        block = after.split("Stream #")[0]
        tag = re.search(r"DURATION *: *(\d+):(\d+):(\d+(?:\.\d+)?)", block)
        return None if tag is None else int(tag.group(1)) * 3600 + int(tag.group(2)) * 60 + float(tag.group(3))

    @staticmethod
    def _subtitles(text: str) -> tuple[SubtitleStreamFacts, ...]:
        found = re.finditer(r"Stream #\d+:\d+(?:\[[^\]]*\])?(?:\((\w+)\))?: Subtitle: (\w+)([^\n]*)", text)
        return tuple(SubtitleStreamFacts(m.group(2), m.group(1) or "", "(default)" in m.group(3), "(forced)" in m.group(3)) for m in found)

    def facts(self, path: Path) -> MediaFacts:
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg")
        run = subprocess.run([exe, "-hide_banner", "-i", str(path)], capture_output=True, text=True, errors="replace")
        return self.parse(run.stderr, str(path))
