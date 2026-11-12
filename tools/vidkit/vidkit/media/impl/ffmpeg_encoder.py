"""Encodes raw RGB frames into an H.264 video with ffmpeg, the way render_lib.encode does (rawvideo through a pipe)."""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path
from typing import Iterator

from vidkit.core import Composition
from vidkit.render import Encoder

from ..models.errors import MediaError, ToolNotFound

__all__ = ["FfmpegEncoder"]


class FfmpegEncoder(Encoder):
    """Frames go to ffmpeg's stdin; audio (optional) is muxed as AAC; the video is BT.709, yuv420p.

    >>> FfmpegEncoder(ffmpeg="ffmpeg").executable
    'ffmpeg'
    """

    def __init__(self, ffmpeg: str = "ffmpeg", crf: int = 20, preset: str = "medium") -> None:
        self.executable = ffmpeg
        self._crf, self._preset = crf, preset

    def _command(self, composition: Composition, audio: Path | None, out: Path) -> list[str]:
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg and make sure `ffmpeg` runs in a terminal")
        cmd = [exe, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{composition.width}x{composition.height}",
               "-r", str(composition.fps), "-i", "-"]
        if audio is not None:
            cmd += ["-i", str(audio)]
        cmd += ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
                "-color_trc", "bt709", "-color_range", "tv", "-c:v", "libx264", "-profile:v", "high", "-crf", str(self._crf),
                "-preset", self._preset, "-g", "60"]
        if audio is not None:
            cmd += ["-c:a", "aac", "-b:a", "128k", "-shortest"]
        return cmd + ["-movflags", "+faststart", str(out)]

    @staticmethod
    def _close(stream) -> None:
        try:
            stream.close()
        except OSError:
            pass                                    # the pipe is already broken; the caller reports the real error

    def encode(self, frames: Iterator[bytes], composition: Composition, audio: Path | None, out: Path) -> None:
        proc = subprocess.Popen(self._command(composition, audio, Path(out)), stdin=subprocess.PIPE, stderr=subprocess.PIPE)
        try:
            for raw in frames:
                proc.stdin.write(raw)
        except BrokenPipeError:
            pass
        except BaseException:
            proc.kill()
            self._close(proc.stdin)
            proc.wait()
            self._close(proc.stderr)
            Path(out).unlink(missing_ok=True)       # no half-written video is left behind
            raise
        self._close(proc.stdin)
        err = proc.stderr.read().decode(errors="replace")
        self._close(proc.stderr)
        if proc.wait() != 0:
            Path(out).unlink(missing_ok=True)       # a failed run never leaves a partial video
            raise MediaError("ffmpeg failed: " + err.strip(), file=str(out), fix="read the ffmpeg message and check the input frames")
