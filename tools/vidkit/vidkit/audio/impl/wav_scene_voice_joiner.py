"""Joins scene voice clips into one voice file."""
from __future__ import annotations

import sys
import tempfile
import wave
from array import array
from collections.abc import Sequence
from pathlib import Path

from ..contracts.voice import AudioDecoder, SceneVoiceJoiner
from ..models.errors import AudioError
from ..models.voice import PausePlan

__all__ = ["WavSceneVoiceJoiner"]


class WavSceneVoiceJoiner(SceneVoiceJoiner):
    """Each clip is decoded to a mono 16-bit WAV by the injected decoder and copied whole (nothing is cut, so no clip can come out silent) between the silences of the
    plan. All clips must have the sample rate of the first.

    >>> WavSceneVoiceJoiner.join.__name__
    'join'
    """

    def __init__(self, decoder: AudioDecoder) -> None:
        self._decoder = decoder

    @staticmethod
    def _read(path: Path) -> tuple[int, array]:
        with wave.open(str(path), "rb") as w:
            if w.getnchannels() != 1 or w.getsampwidth() != 2:
                raise AudioError("the decoded clip is not mono 16-bit", file=str(path), fix="decode the clip to mono 16-bit PCM")
            samples = array("h")
            samples.frombytes(w.readframes(w.getnframes()))
            rate = w.getframerate()
        if sys.byteorder == "big":
            samples.byteswap()
        return rate, samples

    def windows(self, clips: Sequence[Path], plan: PausePlan) -> list[tuple[float, float]]:
        if not clips:
            raise AudioError("there are no clips to join", fix="give the voice clip of at least one scene")
        found, at, rate = [], plan.lead, None
        with tempfile.TemporaryDirectory() as tmp:
            for k, clip in enumerate(clips):
                try:
                    clip_rate, samples = self._read(self._decoder.decode(Path(clip), Path(tmp) / f"c{k}.wav"))
                except AudioError as e:
                    raise AudioError(e.message, file=str(clip), fix=e.fix) from e
                rate = rate or clip_rate
                length = len(samples) / clip_rate
                found.append((at, at + length))
                at += length + (plan.before_last if k + 2 == len(clips) else plan.scene_gap)
        return found

    def join(self, clips: Sequence[Path], plan: PausePlan, out: Path) -> Path:
        if not clips:
            raise AudioError("there are no clips to join", file=str(out), fix="give the voice clip of at least one scene")
        result, rate = array("h"), None
        with tempfile.TemporaryDirectory() as tmp:
            for k, clip in enumerate(clips):
                try:
                    clip_rate, samples = self._read(self._decoder.decode(Path(clip), Path(tmp) / f"c{k}.wav"))
                except AudioError as e:
                    raise AudioError(e.message, file=str(clip), fix=e.fix) from e
                if rate is None:
                    rate = clip_rate
                    result.frombytes(bytes(2 * round(plan.lead * rate)))
                elif clip_rate != rate:
                    raise AudioError(f"the clip has {clip_rate} Hz, the first has {rate} Hz", file=str(clip), fix="make every clip with the same sample rate")
                result.extend(samples)
                if k + 1 < len(clips):
                    gap = plan.before_last if k + 2 == len(clips) else plan.scene_gap
                    result.frombytes(bytes(2 * round(gap * rate)))
        result.frombytes(bytes(2 * round(plan.end * rate)))
        if sys.byteorder == "big":
            result.byteswap()
        out = Path(out)
        out.parent.mkdir(parents=True, exist_ok=True)
        with wave.open(str(out), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(rate)
            w.writeframes(result.tobytes())
        return out
