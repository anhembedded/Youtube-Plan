"""Remuxes a new audio track onto an existing H.264 video stream with ffmpeg (EPIC-021B, VK-85)."""
from __future__ import annotations

import os
import shutil
import subprocess
import time
from pathlib import Path

from vidkit.core import SubtitleTrack

from ..contracts.remuxer import MediaRemuxer
from ..models.errors import MediaError, ToolNotFound
from .ffmpeg_args import audio_codec_args, ffmpeg_base_args
from .subtitle_args import stream_args

__all__ = ["FfmpegRemuxer"]


class FfmpegRemuxer(MediaRemuxer):
    """Copies the H.264 video stream (`-c:v copy`) and encodes the mixed audio as AAC.

    >>> cmd = FfmpegRemuxer.command("ffmpeg", Path("in.mkv"), Path("mix.wav"), Path("out.mkv"), 2.0)
    >>> ("-c:v" in cmd and "copy" in cmd and "-c:a" in cmd and "aac" in cmd)
    True
    """

    def __init__(self, ffmpeg: str = "ffmpeg") -> None:
        self.executable = ffmpeg

    @staticmethod
    def command(exe: str, video_in: Path, audio_in: Path, video_out: Path, seconds: float, subtitle: SubtitleTrack | None = None) -> list[str]:
        """Build the ffmpeg remux command list (pure). The old track is never copied and nothing ends at the shortest stream: the last cue would be lost."""
        inputs = ["-i", video_in.as_posix(), "-i", audio_in.as_posix()]
        maps = ["-map", "0:v:0", "-map", "1:a:0"]
        if subtitle is not None:
            inputs += ["-i", subtitle.path.as_posix()]
            maps += ["-map", "2:s:0"]
        return [*ffmpeg_base_args(exe, loglevel="error"), *inputs, *maps, "-c:v", "copy", *audio_codec_args(),
                *stream_args(True, subtitle), "-t", f"{seconds:g}", video_out.as_posix()]

    def remux_audio(self, video_in: Path, audio_in: Path, video_out: Path, seconds: float, subtitle: SubtitleTrack | None = None) -> None:
        """Mux `audio_in` onto `video_in`'s video stream and write `video_out`."""
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg and make sure `ffmpeg` runs in a terminal")
        src, aud, dst = Path(video_in), Path(audio_in), Path(video_out)
        in_place = src.resolve() == dst.resolve()
        target = dst.with_name(f".{dst.stem}.remux_tmp{dst.suffix}") if in_place else dst
        try:
            proc = subprocess.run(self.command(exe, src, aud, target, seconds, subtitle), capture_output=True, text=True)
            if proc.returncode != 0:
                raise MediaError(f"ffmpeg remux failed: {proc.stderr.strip()}", file=str(dst), fix="check that the input video and audio files are valid")
            if in_place:
                for attempt in range(5):
                    try:
                        os.replace(target, dst)
                        break
                    except PermissionError:
                        if attempt == 4:
                            raise
                        time.sleep(0.2)
        finally:
            if in_place and target.exists():
                target.unlink(missing_ok=True)
