"""Reads the subtitle track of a video back with ffmpeg (VK-105, D-186)."""
from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path

from vidkit.audio import AudioError, SrtReader
from vidkit.qa import SubtitleExtractor, SubtitleLine

from ..models.errors import MediaError, ToolNotFound

__all__ = ["FfmpegSubtitleExtractor"]


class FfmpegSubtitleExtractor(SubtitleExtractor):
    """Writes stream `0:s:0` to a temporary SRT file and reads it.

    >>> FfmpegSubtitleExtractor("ffmpeg").executable
    'ffmpeg'
    """

    def __init__(self, ffmpeg: str = "ffmpeg") -> None:
        self.executable = ffmpeg

    def extract(self, video: Path) -> list[SubtitleLine]:
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "track.srt"
            run = subprocess.run([exe, "-y", "-loglevel", "error", "-i", Path(video).as_posix(), "-map", "0:s:0", "-f", "srt", out.as_posix()],
                                 capture_output=True, text=True, errors="replace")
            if run.returncode != 0:
                raise MediaError("ffmpeg could not read a subtitle track: " + run.stderr.strip(), file=str(video), fix="build the video again")
            try:
                cues = SrtReader().read(out)
            except AudioError as e:
                raise MediaError(f"the subtitle track holds no readable cue ({e})", file=str(video), fix="build the video again") from e
        return [SubtitleLine(c.start, c.end, c.lines or (c.text,)) for c in cues]
