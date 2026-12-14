"""Makes the captions of a timeline with the same splitter that makes them for a script today (VK-167)."""
from __future__ import annotations

from collections.abc import Sequence

from vidkit.audio import CaptionSplitter, Cue

from ..contracts.caption_planner import CaptionPlanner

__all__ = ["SplitterCaptionPlanner"]


class SplitterCaptionPlanner(CaptionPlanner):
    """Each line is split on its own, so no caption crosses from one spoken line into the next.

    >>> SplitterCaptionPlanner.cues.__name__
    'cues'
    """

    def __init__(self, splitter: CaptionSplitter) -> None:
        self._splitter = splitter

    def cues(self, lines: Sequence[tuple[float, float, str]]) -> list[Cue]:
        out: list[Cue] = []
        for start, end, text in sorted(lines):
            out.extend(self._splitter.split(text, start, end))
        return out
