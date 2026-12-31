"""Encoders that keep the alpha channel: a PNG sequence and Apple ProRes 4444 (VK-140, D-199 section 3.13)."""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path
from typing import Iterator

from PIL import Image

from vidkit.core import Composition
from vidkit.render import Encoder

from ..models.errors import MediaError, ToolNotFound
from .ffmpeg_args import ffmpeg_base_args

__all__ = ["PngSequenceEncoder", "ProResAlphaEncoder"]


class PngSequenceEncoder(Encoder):
    """Writes `out/00001.png`, `out/00002.png` ... from RGBA frames; no audio, no ffmpeg.

    >>> PngSequenceEncoder.encode.__name__
    'encode'
    """

    def encode(self, frames: Iterator[bytes], composition: Composition, audio: Path | None, out: Path) -> None:
        out = Path(out)
        made = not out.exists()
        out.mkdir(parents=True, exist_ok=True)
        for old in out.glob("[0-9][0-9][0-9][0-9][0-9].png"):   # frames of an earlier, longer export
            old.unlink()
        try:
            for i, raw in enumerate(frames, 1):
                Image.frombytes("RGBA", composition.size, raw).save(out / f"{i:05d}.png")
        except BaseException:
            if made:
                shutil.rmtree(out, ignore_errors=True)                  # no half-written sequence is left behind
            raise


class ProResAlphaEncoder(Encoder):
    """Pipes RGBA frames to `ffmpeg -c:v prores_ks -profile:v 4444 -pix_fmt yuva444p10le`, a `.mov` with an alpha channel.

    >>> ProResAlphaEncoder(ffmpeg="ffmpeg").executable
    'ffmpeg'
    """

    def __init__(self, ffmpeg: str = "ffmpeg") -> None:
        self.executable = ffmpeg

    def command(self, composition: Composition, out: Path) -> list[str]:
        """The ffmpeg command line for `composition` written to `out`."""
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg, or export a PNG sequence with `--alpha png`")
        return [*ffmpeg_base_args(exe, loglevel="error"), "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{composition.width}x{composition.height}", "-r", str(composition.fps), "-i", "-",
                "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", Path(out).as_posix()]

    def encode(self, frames: Iterator[bytes], composition: Composition, audio: Path | None, out: Path) -> None:
        proc = subprocess.Popen(self.command(composition, Path(out)), stdin=subprocess.PIPE, stderr=subprocess.PIPE)
        try:
            for raw in frames:
                proc.stdin.write(raw)
            proc.stdin.close()
            err = proc.stderr.read().decode(errors="replace")
        except BaseException:
            proc.kill()
            proc.wait()
            Path(out).unlink(missing_ok=True)
            raise
        if proc.wait() != 0:
            Path(out).unlink(missing_ok=True)
            raise MediaError("ffmpeg failed: " + err.strip(), file=str(out), fix="this ffmpeg may lack the prores_ks encoder: export a PNG sequence with `--alpha png`")
