"""Joins the voice line files of a timeline into one track and keeps it while the lines do not change (VK-167)."""
from __future__ import annotations

import hashlib
import json
from collections.abc import Sequence
from pathlib import Path

from vidkit.core import SoundCue, SoundMixer, VidkitError

from ..contracts.voice_joiner import VoiceJoiner

__all__ = ["HashedVoiceJoiner"]


class HashedVoiceJoiner(VoiceJoiner):
    """The track is stored with the hash of the line files (their bytes), seconds and levels in a `.hash` file beside it; the same hash means the same track.

    >>> HashedVoiceJoiner.join.__name__
    'join'
    """

    def __init__(self, mixer: SoundMixer) -> None:
        self._mixer = mixer

    def join(self, lines: Sequence[tuple[Path, float, float, float]], seconds: float, out: Path) -> Path:
        key = self._key(lines, seconds)
        stamp = out.with_suffix(".hash")
        if out.is_file() and stamp.is_file() and stamp.read_text(encoding="utf-8") == key:
            return out
        cues = [SoundCue(path, start, gain, clip=(0.0, length)) for path, start, length, gain in lines]
        out.parent.mkdir(parents=True, exist_ok=True)
        stamp.unlink(missing_ok=True)      # a mix that fails half way must not leave a stamp beside a partial track
        self._mixer.mix(cues, seconds, out)
        stamp.write_text(key, encoding="utf-8", newline="\n")
        return out

    @staticmethod
    def _key(lines: Sequence[tuple[Path, float, float, float]], seconds: float) -> str:
        digest = hashlib.sha256()
        for path, start, length, gain in lines:
            if not path.is_file():
                raise VidkitError(f"the voice file {path.name} does not exist", file=str(path), fix="record the line or correct `audio` of its voice clip in timeline.json")
            digest.update(path.read_bytes())
            digest.update(json.dumps([round(start, 6), round(length, 6), gain]).encode())
        digest.update(json.dumps(round(seconds, 6)).encode())
        return digest.hexdigest()
