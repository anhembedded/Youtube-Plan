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

REFERENCE_PERCENTILE = 0.98
REFERENCE_MIN_HOPS = 50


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
        ref = self._reference(rms)
        return EnvelopeSamples(step / ch / rate, tuple(min(1.0, v / ref) if ref > 0 else 0.0 for v in rms))

    @staticmethod
    def _reference(rms: list[float]) -> float:
        """The loudness that counts as 1: the 98th percentile of the hops, so one click or plosive does not flatten the rest (the peak is used when there are fewer than 50 hops)."""
        if len(rms) < REFERENCE_MIN_HOPS:
            return max(rms, default=0.0)
        return sorted(rms)[min(len(rms) - 1, int(len(rms) * REFERENCE_PERCENTILE))]

    @staticmethod
    def _rms(block: array.array) -> float:
        return math.sqrt(sum(s * s for s in block) / len(block)) if len(block) else 0.0
