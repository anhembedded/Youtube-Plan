"""Port: the subtitle cues of a timeline, made from the text of its voice lines (VK-167, D-212)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence

from vidkit.audio import Cue

__all__ = ["CaptionPlanner"]


class CaptionPlanner(ABC):
    """Cuts each line's text into captions that can be read in the seconds of the line.

    >>> sorted(CaptionPlanner.__abstractmethods__)
    ['cues']
    """

    @abstractmethod
    def cues(self, lines: Sequence[tuple[float, float, str]]) -> list[Cue]:
        """The captions of every `(start, end, text)` line, in time order, each inside its line and holding every word once."""
