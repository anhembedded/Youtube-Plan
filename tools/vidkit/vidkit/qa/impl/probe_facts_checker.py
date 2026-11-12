"""Checks a rendered file against its composition."""
from __future__ import annotations

from pathlib import Path

from vidkit.core import Composition

from ..contracts.checks import FactsChecker, MediaProbe
from ..models.finding import Finding

__all__ = ["ProbeFactsChecker"]


class ProbeFactsChecker(FactsChecker):
    """Size, fps, duration (within `tolerance_frames` frames), one video stream and one audio stream (none when `expect_audio` is false).

    >>> ProbeFactsChecker(None).check.__name__
    'check'
    """

    def __init__(self, probe: MediaProbe, tolerance_frames: int = 1, expect_audio: bool = True) -> None:
        self._probe, self._tol, self._audio = probe, tolerance_frames, (1 if expect_audio else 0)

    def check(self, path: Path, composition: Composition) -> list[Finding]:
        f = self._probe.facts(path)
        out: list[Finding] = []
        if (f.width, f.height) != composition.size:
            out.append(Finding("FACT-SIZE", f"size is {f.width}x{f.height}, expected {composition.width}x{composition.height}", file=str(path)))
        if abs(f.fps - composition.fps) > 0.01:
            out.append(Finding("FACT-FPS", f"fps is {f.fps}, expected {composition.fps}", file=str(path)))
        if abs(f.duration - composition.seconds) > self._tol / composition.fps:
            out.append(Finding("FACT-DURATION", f"duration is {f.duration:.3f} s, expected {composition.seconds} s", file=str(path)))
        if f.video_streams != 1 or f.audio_streams != self._audio:
            out.append(Finding("FACT-STREAMS", f"{f.video_streams} video and {f.audio_streams} audio streams, expected 1 and {self._audio}", file=str(path)))
        return out
