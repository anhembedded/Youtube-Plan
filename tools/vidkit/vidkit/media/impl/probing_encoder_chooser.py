"""Chooses the H.264 encoder by really encoding one small picture with it (EPIC-014D, D-116)."""
from __future__ import annotations

import shutil
import subprocess

from ..contracts.encoder_chooser import ENCODER_CHOICES, EncoderChooser
from ..models.errors import MediaError
from .ffmpeg_args import ffmpeg_base_args

__all__ = ["ProbingEncoderChooser"]

HARDWARE_PAIRS = (("nvenc", "h264_nvenc"), ("amf", "h264_amf"), ("qsv", "h264_qsv"))
CPU = "libx264"
PROBE_SECONDS = 30


class ProbingEncoderChooser(EncoderChooser):
    """A name in `ffmpeg -encoders` proves nothing (a Linux server or a PC without the card still lists `h264_nvenc`), so a hardware encoder counts only when one
    small frame goes through it; the answer is kept per instance. `auto` never fails: with no working hardware encoder it gives `libx264`, which runs everywhere.

    >>> ProbingEncoderChooser(ffmpeg="ffmpeg").choose("cpu")
    'libx264'
    """

    def __init__(self, ffmpeg: str = "ffmpeg") -> None:
        self.executable = ffmpeg
        self._works: dict[str, bool] = {}

    def _probe(self, codec: str) -> bool:
        exe = shutil.which(self.executable)
        if exe is None:
            return False
        cmd = [*ffmpeg_base_args(exe, overwrite=False, loglevel="error"), "-f", "lavfi", "-i", "color=c=gray:s=256x256:r=30:d=0.2", "-frames:v", "1", "-pix_fmt", "yuv420p", "-c:v", codec, "-f", "null", "-"]
        try:
            return subprocess.run(cmd, capture_output=True, timeout=PROBE_SECONDS).returncode == 0
        except (OSError, subprocess.SubprocessError):
            return False

    def _works_here(self, codec: str) -> bool:
        if codec not in self._works:
            self._works[codec] = self._probe(codec)
        return self._works[codec]

    def choose(self, preference: str) -> str:
        if preference not in ENCODER_CHOICES:
            raise ValueError(f"the encoder choice must be one of {', '.join(ENCODER_CHOICES)}, not {preference!r}")
        if preference == "cpu":
            return CPU
        hardware = dict(HARDWARE_PAIRS)
        if preference == "auto":
            return next((codec for _, codec in HARDWARE_PAIRS if self._works_here(codec)), CPU)
        codec = hardware[preference]
        if not self._works_here(codec):
            raise MediaError(f"the {preference} encoder ({codec}) does not work on this machine: ffmpeg could not encode a test picture with it", file=codec,
                             fix="use --encoder auto (picks what works here) or --encoder cpu")
        return codec
