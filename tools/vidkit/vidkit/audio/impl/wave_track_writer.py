"""A silent WAV track from the standard library."""
from __future__ import annotations

import wave
from pathlib import Path

from ..contracts.track_writer import TrackWriter

__all__ = ["WaveTrackWriter"]


class WaveTrackWriter(TrackWriter):
    """Mono 16-bit PCM at `rate` Hz.

    >>> import tempfile
    >>> p = WaveTrackWriter().silence(Path(tempfile.mkdtemp()) / "s.wav", 0.5)
    >>> wave.open(str(p)).getnframes()
    22050
    """

    def __init__(self, rate: int = 44100) -> None:
        self._rate = rate

    def silence(self, path: Path, seconds: float) -> Path:
        path = Path(path)
        with wave.open(str(path), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(self._rate)
            w.writeframes(b"\x00\x00" * round(seconds * self._rate))
        return path
