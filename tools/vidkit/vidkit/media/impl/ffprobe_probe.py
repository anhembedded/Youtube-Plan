"""Reads file facts with ffprobe."""
from __future__ import annotations

import json
import shutil
import subprocess
from fractions import Fraction
from pathlib import Path

from vidkit.core import MediaFacts, SubtitleStreamFacts
from vidkit.qa import MediaProbe

from ..models.errors import MediaError, ToolNotFound
from .ffmpeg_args import ffprobe_base_args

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
        run = subprocess.run([*ffprobe_base_args(exe), "-print_format", "json", "-show_format", "-show_streams", str(path)], capture_output=True, text=True)
        if run.returncode != 0:
            raise MediaError("ffprobe failed: " + run.stderr.strip(), file=str(path), fix="check that the file is a video")
        data = json.loads(run.stdout)
        video = [s for s in data["streams"] if s["codec_type"] == "video"]
        audio = [s for s in data["streams"] if s["codec_type"] == "audio"]
        if not video:
            raise MediaError("the file has no video stream", file=str(path))
        v = video[0]
        try:
            return MediaFacts(int(v["width"]), int(v["height"]), self._fps(v), self._duration(v, data),
                              len(video), len(audio), data["format"].get("format_name", ""), self._subtitles(data["streams"]))
        except (KeyError, ValueError, ZeroDivisionError) as e:
            raise MediaError(f"ffprobe gave unusable facts ({e!r})", file=str(path), fix="check that the file is a complete video") from e

    @staticmethod
    def _fps(video: dict) -> float:
        """The frame rate of the picture. `r_frame_rate` is the smallest rate that can show every timestamp: a Matroska file of 1 frame a second reports `2/1`, so when it is at least
        1.5 times the valid `avg_frame_rate` the average is the real rate (VK-179); otherwise `r_frame_rate` stands, as it always did."""
        rate = float(Fraction(video["r_frame_rate"]))
        try:
            average = float(Fraction(video.get("avg_frame_rate") or "0/0"))
        except (ValueError, ZeroDivisionError):
            return rate
        return average if average > 0 and rate >= 1.5 * average else rate

    @staticmethod
    def _duration(video: dict, data: dict) -> float:
        """The length of the picture: Matroska keeps it in the `DURATION` tag of the stream, and its container also counts the sound's tail (D-186)."""
        tag = video.get("tags", {}).get("DURATION")
        if tag is None:
            return float(data["format"]["duration"])
        hours, minutes, seconds = tag.split(":")
        return int(hours) * 3600 + int(minutes) * 60 + float(seconds)

    @staticmethod
    def _subtitles(streams: list[dict]) -> tuple[SubtitleStreamFacts, ...]:
        return tuple(SubtitleStreamFacts(s.get("codec_name", ""), s.get("tags", {}).get("language", ""), bool(s.get("disposition", {}).get("default")),
                                         bool(s.get("disposition", {}).get("forced"))) for s in streams if s["codec_type"] == "subtitle")
