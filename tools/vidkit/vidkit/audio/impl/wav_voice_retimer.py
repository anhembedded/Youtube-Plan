"""Cuts a voice into sentences and joins them again with chosen pauses."""
from __future__ import annotations

import sys
import tempfile
import wave
from array import array
from collections.abc import Sequence
from pathlib import Path

from ..contracts.voice import AudioDecoder, VoiceRetimer, VoiceTimeline
from ..models.errors import AudioError
from ..models.voice import PausePlan, SentenceSpan

__all__ = ["WavVoiceRetimer"]


class WavVoiceRetimer(VoiceRetimer):
    """The voice is decoded once to a mono 16-bit WAV and every piece is a slice of its samples, so a piece cannot come out silent (the old tool seeked on the
    output and left later pieces mute, VK-22). A piece starts `pad_before` seconds before its sentence and ends `pad_after` after it, never past the middle of the
    pause it shares with its neighbour, and fades in over `fade_in` and out over `fade_out` seconds so a join does not click. Only the silences between pieces
    are set by the plan (when two sentences are closer than `join_gap` seconds, 0.09 in the old tool, the cut falls in the middle of the gap): `sentence_gap` inside a scene, `before_last` before the last scene, `scene_gap` between other scenes.

    >>> WavVoiceRetimer.retime.__name__
    'retime'
    """

    def __init__(self, timeline: VoiceTimeline, decoder: AudioDecoder, pad_before: float = 0.04, pad_after: float = 0.05, fade_in: float = 0.012,
                 fade_out: float = 0.02, join_gap: float = 0.09) -> None:
        self._timeline, self._decoder = timeline, decoder
        self._before, self._after, self._fade_in, self._fade_out, self._join = pad_before, pad_after, fade_in, fade_out, join_gap

    @staticmethod
    def _read(path: Path) -> tuple[int, array]:
        with wave.open(str(path), "rb") as w:
            if w.getnchannels() != 1 or w.getsampwidth() != 2:
                raise AudioError("the decoded voice is not mono 16-bit", file=str(path), fix="decode the voice to mono 16-bit PCM")
            samples = array("h")
            samples.frombytes(w.readframes(w.getnframes()))
            rate = w.getframerate()
        if sys.byteorder == "big":
            samples.byteswap()
        return rate, samples

    def _window(self, kept: Sequence[SentenceSpan], i: int) -> tuple[float, float]:
        a, b = kept[i].start, kept[i].end
        t0, t1 = max(0.0, a - self._before), b + self._after
        if i > 0 and a - kept[i - 1].end < self._join:
            t0 = max(t0, (kept[i - 1].end + a) / 2)
        if i + 1 < len(kept):
            t1 = min(t1, (b + kept[i + 1].start) / 2)
        return t0, t1

    def _piece(self, samples: array, rate: int, t0: float, t1: float) -> array:
        piece = array("h", samples[round(t0 * rate):round(t1 * rate)])
        for n, rising in ((min(len(piece), round(self._fade_in * rate)), True), (min(len(piece), round(self._fade_out * rate)), False)):
            for k in range(n):
                index = k if rising else len(piece) - 1 - k
                piece[index] = int(piece[index] * (k + 1) / (n + 1))
        return piece

    @staticmethod
    def _gap(plan: PausePlan, here: SentenceSpan, following: SentenceSpan, last_scene: str) -> float:
        if following.scene == here.scene:
            return plan.sentence_gap
        return plan.before_last if following.scene == last_scene else plan.scene_gap

    def retime(self, scenes: Sequence[tuple[str, str]], voice: Path, plan: PausePlan, out: Path) -> Path:
        if Path(out).resolve() == Path(voice).resolve():
            raise AudioError("the output would overwrite the voice file", file=str(voice), fix="write the new voice to another file")
        kept = [s for k, s in enumerate(self._timeline.spans(scenes, voice), 1) if k not in plan.drop]
        if not kept:
            raise AudioError("every sentence was dropped", file=str(voice), fix="keep at least one sentence")
        with tempfile.TemporaryDirectory() as tmp:
            rate, samples = self._read(self._decoder.decode(voice, Path(tmp) / "voice.wav"))
        result = array("h", bytes(2 * round(plan.lead * rate)))
        for i, span in enumerate(kept):
            result.extend(self._piece(samples, rate, *self._window(kept, i)))
            if i + 1 < len(kept):
                result.frombytes(bytes(2 * round(self._gap(plan, span, kept[i + 1], kept[-1].scene) * rate)))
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
