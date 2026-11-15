"""The abstract readers and analysts of the pacing of a voice (VK-65)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence
from pathlib import Path

from ..models.cue import Cue
from ..models.pacing import PacingReport, PacingRules, PauseMark

__all__ = ["PacingAnalyst", "PauseMarkReader"]


class PauseMarkReader(ABC):
    """Reads the pause marks an editor wrote into a script.

    >>> sorted(PauseMarkReader.__abstractmethods__)
    ['read']
    """

    @abstractmethod
    def read(self, script: Path) -> tuple[PauseMark, ...]:
        """The marks of every scene, in script order; `AudioError` naming the file when the script has no scene table."""


class PacingAnalyst(ABC):
    """Measures the pauses and the stretches of speech of a voice (as the cues of its subtitles) against the marks and the rules.

    >>> sorted(PacingAnalyst.__abstractmethods__)
    ['analyse']
    """

    @abstractmethod
    def analyse(self, texts: Sequence[tuple[str, str]], marks: Sequence[PauseMark], cues: Sequence[Cue], rules: PacingRules) -> PacingReport:
        """`texts` is `(scene, voice-over)` in order. A mark at the end of a cue is checked against the gap that follows that cue; a mark inside a cue cannot be measured and
        is reported as `PACE-MARK`; a stretch of speech longer than `rules.longest_speech` is `PACE-RUN`. Nothing is changed."""
