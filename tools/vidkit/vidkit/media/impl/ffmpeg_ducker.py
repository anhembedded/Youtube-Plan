"""Ffmpeg sidechaincompress adapter implementing `audio.AudioDucker` (VK-121)."""
from __future__ import annotations

import subprocess
from pathlib import Path

from vidkit.audio import AudioDucker
from vidkit.core import VidkitError

__all__ = ["FfmpegDucker"]


class FfmpegDucker(AudioDucker):
    """Ducks `music` under `voice` using `ffmpeg sidechaincompress`.

    >>> FfmpegDucker.duck.__name__
    'duck'
    """

    def __init__(self, ffmpeg: str = "ffmpeg") -> None:
        self._ffmpeg = ffmpeg

    def duck(self, voice: Path, music: Path, out: Path,
             threshold_db: float = -24.0, ratio: float = 4.0,
             attack_ms: float = 20.0, release_ms: float = 250.0) -> None:
        if attack_ms <= 0 or release_ms <= 0 or ratio < 1.0:
            raise VidkitError("invalid ducking parameters", fix="ensure attack_ms > 0, release_ms > 0, ratio >= 1.0")
        if not voice.is_file() or not music.is_file():
            raise VidkitError("voice or music file missing for ducking", file=str(voice), fix="provide existing audio files")
        thresh = 10 ** (threshold_db / 20.0)
        filt = f"[1:a][0:a]sidechaincompress=threshold={thresh:.4f}:ratio={ratio:.2f}:attack={attack_ms:.1f}:release={release_ms:.1f}[bg];[0:a][bg]amix=inputs=2:duration=first"
        cmd = [self._ffmpeg, "-y", "-i", str(voice), "-i", str(music), "-filter_complex", filt, str(out)]
        res = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if res.returncode != 0:
            raise VidkitError(f"ffmpeg ducking failed: {res.stderr.strip()[:200]}", file=str(out), fix="check audio inputs and ffmpeg")
