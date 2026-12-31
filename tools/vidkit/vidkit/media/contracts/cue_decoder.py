"""Abstract decoder turning one SoundCue into float32 stereo PCM frames (EPIC-059C)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from vidkit.core import SoundCue

__all__ = ["CueDecoder"]


class CueDecoder(ABC):
    """Decodes a single audio cue at its own active length (no full-timeline padding).

    >>> CueDecoder.__abstractmethods__ == frozenset({"decode", "probe_duration"})
    True
    """

    @abstractmethod
    def probe_duration(self, cue: SoundCue) -> float:
        """Return the cue's active output duration in seconds (after clip, speed and seconds)."""

    @abstractmethod
    def decode(self, cue: SoundCue, rate: int) -> Any:
        """Return a 2D ``float32`` numpy array ``(frames, 2)`` at ``rate`` with fades and gain applied."""

    def decode_window(self, cue: SoundCue, rate: int, offset_frame: int, end_frame: int) -> Any:
        """Return frames ``[offset_frame, end_frame)`` of the cue output at ``rate`` with fades and gain."""
        arr = self.decode(cue, rate)
        if len(arr) == 0:
            return arr
        lo = max(0, offset_frame)
        hi = min(len(arr), end_frame)
        return arr[lo:hi] if hi > lo else arr[:0]
