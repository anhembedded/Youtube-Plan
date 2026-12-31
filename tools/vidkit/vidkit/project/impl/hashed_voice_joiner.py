"""Joins the voice line files of a timeline into one track and keeps it while the lines do not change (VK-167)."""
from __future__ import annotations

import hashlib
import json
from collections.abc import Sequence
from pathlib import Path

from vidkit.core import Reporter, SoundCue, SoundMixer, VidkitError

from ..contracts.voice_joiner import VoiceJoiner
from .audio_mix_cache import ProgressMixer

__all__ = ["HashedVoiceJoiner"]


class HashedVoiceJoiner(VoiceJoiner):
    """The track is stored with the hash of the line files (their bytes), seconds and levels in a `.hash` file beside it; the same hash means the same track.

    >>> HashedVoiceJoiner.join.__name__
    'join'
    """

    def __init__(self, mixer: SoundMixer, reporter: Reporter | None = None) -> None:
        self._mixer = mixer
        self._reporter = reporter

    def join(self, lines: Sequence[tuple[Path, float, float, float]], seconds: float, out: Path) -> Path:
        key = self._key(lines, seconds, self._mixer)
        stamp = out.with_suffix(".hash")
        if out.is_file() and out.stat().st_size > 0 and stamp.is_file():
            try:
                stored = stamp.read_text(encoding="utf-8").strip()
            except (OSError, UnicodeDecodeError):
                stored = ""
            if stored == key:
                if self._reporter is not None:
                    self._reporter.info(f"voice join cache hit: {out.name} ({len(lines)} lines)")
                return out
        cues = [SoundCue(path, start, gain, clip=(0.0, length)) for path, start, length, gain in lines]
        out.parent.mkdir(parents=True, exist_ok=True)
        stamp.unlink(missing_ok=True)      # a mix that fails half way must not leave a stamp beside a partial track
        if self._reporter is not None:
            self._reporter.info(f"voice join cache miss: {len(cues)} lines, {seconds:.1f} s -> {out.name}")
        if isinstance(self._mixer, ProgressMixer):
            on_prog = (lambda d, t, info: self._reporter.progress("voice join", d, t, info)) if self._reporter is not None else None
            on_warn = self._reporter.warn if self._reporter is not None else None
            try:
                self._mixer.mix_with_progress(cues, seconds, out, None, on_prog, on_warn=on_warn)
            except TypeError:
                self._mixer.mix_with_progress(cues, seconds, out, None, on_prog)
        else:
            self._mixer.mix(cues, seconds, out)
        stamp.write_text(key, encoding="utf-8", newline="\n")
        return out

    @staticmethod
    def _key(lines: Sequence[tuple[Path, float, float, float]], seconds: float, mixer: SoundMixer | None = None) -> str:
        digest = hashlib.sha256()
        if mixer is not None:
            digest.update(json.dumps([type(mixer).__name__, getattr(mixer, "version", "1"), getattr(mixer, "_rate", 48000)]).encode())
        for path, start, length, gain in lines:
            if not path.is_file():
                raise VidkitError(f"the voice file {path.name} does not exist", file=str(path), fix="record the line or correct `audio` of its voice clip in timeline.json")
            digest.update(path.read_bytes())
            digest.update(json.dumps([round(start, 6), round(length, 6), gain]).encode())
        digest.update(json.dumps(round(seconds, 6)).encode())
        return digest.hexdigest()
