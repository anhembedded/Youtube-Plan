"""Encodes raw RGB frames into an H.264 video with ffmpeg, the way render_lib.encode does (rawvideo through a pipe)."""
from __future__ import annotations

import errno
import shutil
import subprocess
import threading
from pathlib import Path
from typing import Iterator

from vidkit.core import Composition
from vidkit.render import Encoder

from ..contracts.command_builder import CommandBuilder
from ..models.errors import MediaError, ToolNotFound
from ..models.profile import EncodeProfile
from .ffmpeg_command_builder import FfmpegCommandBuilder

__all__ = ["FfmpegEncoder"]


class FfmpegEncoder(Encoder):
    """Frames go to ffmpeg's stdin; audio (optional) is muxed as AAC; the video is BT.709, yuv420p.

    >>> FfmpegEncoder(ffmpeg="ffmpeg").executable
    'ffmpeg'
    """

    def __init__(self, ffmpeg: str = "ffmpeg", profile: EncodeProfile | None = None, builder: CommandBuilder | None = None) -> None:
        self.executable = ffmpeg
        self._profile = profile or EncodeProfile.sample()
        self._builder = builder or FfmpegCommandBuilder()

    def _command(self, composition: Composition, audio: Path | None, out: Path) -> list[str]:
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg and make sure `ffmpeg` runs in a terminal")
        return self._builder.build(exe, composition, audio, out, self._profile)

    @staticmethod
    def _close(stream) -> None:
        try:
            stream.close()
        except OSError:
            pass                                    # the pipe is already broken; the caller reports the real error

    def encode(self, frames: Iterator[bytes], composition: Composition, audio: Path | None, out: Path) -> None:
        proc = subprocess.Popen(self._command(composition, audio, Path(out)), stdin=subprocess.PIPE, stderr=subprocess.PIPE)
        err_chunks: list[bytes] = []
        reader = threading.Thread(target=lambda: err_chunks.append(proc.stderr.read()), daemon=True)
        reader.start()
        written, cut = 0, False
        try:
            for raw in frames:
                proc.stdin.write(raw)
                written += 1
        except (BrokenPipeError, OSError) as exc:
            if not isinstance(exc, BrokenPipeError) and exc.errno not in (errno.EPIPE, errno.EINVAL):
                proc.kill()
                self._close(proc.stdin)
                proc.wait()
                reader.join(timeout=1.0)
                self._close(proc.stderr)
                Path(out).unlink(missing_ok=True)
                raise
            cut = True                              # ffmpeg stopped reading; the exit code and stderr say why
        except BaseException:
            proc.kill()
            self._close(proc.stdin)
            proc.wait()
            reader.join(timeout=1.0)
            self._close(proc.stderr)
            Path(out).unlink(missing_ok=True)       # no half-written video is left behind
            raise
        self._close(proc.stdin)
        reader.join()
        self._close(proc.stderr)
        err = b"".join(err_chunks).decode(errors="replace")
        code = proc.wait()
        if code != 0:
            Path(out).unlink(missing_ok=True)       # a failed run never leaves a partial video
            raise MediaError("ffmpeg failed: " + err.strip(), file=str(out), fix="read the ffmpeg message and check the input frames")
        if cut:
            Path(out).unlink(missing_ok=True)
            detail = f" (stderr: {err.strip()})" if err.strip() else " (stderr empty; ffmpeg may have exited on memory/commit pressure or -t)"
            raise MediaError(
                f"ffmpeg stopped reading after {written} of {composition.frames} frames (exit={code}){detail}",
                file=str(out),
                fix="check free RAM/pagefile, verify audio/subtitle durations, or re-run with smaller segments / --workers 1",
            )
