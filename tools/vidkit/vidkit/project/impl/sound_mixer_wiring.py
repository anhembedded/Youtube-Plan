"""Composition-root factory for swappable SoundMixer backends (EPIC-059C)."""
from __future__ import annotations

import importlib.util
import os
from pathlib import Path

from vidkit.core import Reporter, SoundMixer
from vidkit.media import FfmpegSoundMixer, StemAccumulatorMixer

__all__ = ["make_sound_mixer"]


def make_sound_mixer(
    prefer: str | None = None,
    *,
    ffmpeg: str = "ffmpeg",
    rate: int = 48000,
    reporter: Reporter | None = None,
    stem_cache_dir: Path | None = None,
) -> SoundMixer:
    """Select ``StemAccumulatorMixer`` (when numpy is installed) or fall back to ``FfmpegSoundMixer``.

    Reads ``VIDKIT_MIXER=auto|stem|ffmpeg``, ``VIDKIT_POCKET_EQ=1|0`` (default ``1``),
    and ``VIDKIT_EXPORT_STEMS=<dir>`` in the composition root only.

    >>> isinstance(make_sound_mixer("ffmpeg"), FfmpegSoundMixer)
    True
    """
    choice = (prefer if prefer is not None else os.environ.get("VIDKIT_MIXER", "auto")).strip().lower()
    if choice not in ("auto", "stem", "ffmpeg"):
        if reporter is not None:
            reporter.warn(f"unknown VIDKIT_MIXER={choice!r}; falling back to auto")
        choice = "auto"
    if choice == "ffmpeg":
        return FfmpegSoundMixer(ffmpeg, rate)
    has_numpy = importlib.util.find_spec("numpy") is not None
    if not has_numpy:
        if reporter is not None:
            reporter.warn("numpy is not installed; falling back to FfmpegSoundMixer")
        return FfmpegSoundMixer(ffmpeg, rate)
    pocket_env = os.environ.get("VIDKIT_POCKET_EQ", "1").strip().lower()
    pocket_eq = pocket_env not in ("0", "false", "no", "off")
    export_env = os.environ.get("VIDKIT_EXPORT_STEMS", "").strip()
    export_stems_dir = Path(export_env) if export_env else None
    return StemAccumulatorMixer(ffmpeg, rate, stem_cache_dir=stem_cache_dir,
                                pocket_eq=pocket_eq, export_stems_dir=export_stems_dir)
