"""Checks a rendered file against its composition."""
from __future__ import annotations

from pathlib import Path

from vidkit.core import Composition

from ..contracts.checks import FactsChecker, MediaProbe
from ..models.finding import Finding

__all__ = ["ProbeFactsChecker"]


class ProbeFactsChecker(FactsChecker):
    """Size, fps, duration (within `tolerance_frames` frames) and one video and one audio stream.

    >>> ProbeFactsChecker(None).check.__name__
    'check'
    """

    def __init__(self, probe: MediaProbe, tolerance_frames: int = 1) -> None:
        self._probe, self._tol = probe, tolerance_frames

    def check(self, path: Path, composition: Composition) -> list[Finding]:
        f = self._probe.facts(path)
        out: list[Finding] = []
        if (f.width, f.height) != composition.size:
            out.append(Finding("FACT-SIZE", f"size is {f.width}x{f.height}, expected {composition.width}x{composition.height}", file=str(path)))
        if abs(f.fps - composition.fps) > 0.01:
            out.append(Finding("FACT-FPS", f"fps is {f.fps}, expected {composition.fps}", file=str(path)))
        if abs(f.duration - composition.seconds) > self._tol / composition.fps:
            out.append(Finding("FACT-DURATION", f"duration is {f.duration:.3f} s, expected {composition.seconds} s", file=str(path)))
        if f.video_streams != 1 or f.audio_streams != 1:
            out.append(Finding("FACT-STREAMS", f"{f.video_streams} video and {f.audio_streams} audio streams, expected 1 and 1", file=str(path)))
        return out
