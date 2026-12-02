"""Loudness of a WAV file from the root mean square of each hop (VK-139)."""
from __future__ import annotations

import array
import math
import wave
from pathlib import Path

from vidkit.core import VidkitError

from ..contracts.envelope_analyst import EnvelopeAnalyst
from ..models.envelope_samples import EnvelopeSamples

__all__ = ["WaveEnvelopeAnalyst"]


class WaveEnvelopeAnalyst(EnvelopeAnalyst):
    """RMS of every `hop` seconds of a 16-bit WAV file, channels averaged, scaled to 0..1.

    >>> WaveEnvelopeAnalyst(0.05).hop
    0.05
    """

    def __init__(self, hop: float = 0.02) -> None:
        if hop <= 0:
            raise ValueError("hop must be above 0 seconds")
        self.hop = hop

    def envelope(self, source: Path) -> EnvelopeSamples:
        try:
            with wave.open(str(source), "rb") as w:
                rate, ch, width, raw = w.getframerate(), w.getnchannels(), w.getsampwidth(), w.readframes(w.getnframes())
        except (OSError, wave.Error, EOFError) as e:
            raise VidkitError(f"cannot read {source.name} as a WAV file: {e}", file=str(source), fix="use a 16-bit WAV file (decode other formats first)") from e
        if width != 2:
            raise VidkitError(f"{source.name} is {width * 8}-bit; the envelope needs 16-bit", file=str(source), fix="convert the file to 16-bit PCM WAV")
        data = array.array("h")
        data.frombytes(raw[: len(raw) - len(raw) % 2])
        step = max(1, round(rate * self.hop)) * ch
        rms = [self._rms(data[i:i + step]) for i in range(0, len(data), step)]
        peak = max(rms, default=0.0)
        return EnvelopeSamples(step / ch / rate, tuple(v / peak if peak > 0 else 0.0 for v in rms))

    @staticmethod
    def _rms(block: array.array) -> float:
        return math.sqrt(sum(s * s for s in block) / len(block)) if len(block) else 0.0
