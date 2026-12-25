"""The abstract mixer of sound cues into one track (VK-23)."""
from __future__ import annotations

from ..models.errors import VidkitError

from abc import ABC, abstractmethod
from collections.abc import Sequence
from pathlib import Path

from ..models.sound import Loudness, SoundCue

__all__ = ["SoundMixer"]


class SoundMixer(ABC):
    """Lays sound cues on a timeline of a given length.

    >>> sorted(SoundMixer.__abstractmethods__)
    ['mix']
    """

    @abstractmethod
    def mix(self, cues: Sequence[SoundCue], seconds: float, out: Path, loudness: Loudness | None = None) -> Path:
        """Write `out` (a stereo WAV exactly `seconds` long: silence where no cue plays, a cue cut at the end) and return it. A cue's own length is kept. With `loudness` the whole track is set to that integrated loudness and true peak."""

    def mix_ducked_background(self, cues: Sequence[SoundCue], seconds: float, out: Path) -> Path:
        """Write background with the supplied voice cues driving ducking."""
        raise VidkitError("this mixer does not support background stems")
