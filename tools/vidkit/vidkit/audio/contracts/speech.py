"""The abstract readers of subtitles and of the voice-over of a script, and the aligner between them (VK-24, VK-10)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence
from pathlib import Path

from ..models.cue import Cue, SceneSpan

__all__ = ["SceneAligner", "ScriptVoiceReader", "SubtitleReader", "SubtitleWriter"]


class SubtitleReader(ABC):
    """Reads a subtitle file into cues.

    >>> sorted(SubtitleReader.__abstractmethods__)
    ['read']
    """

    @abstractmethod
    def read(self, path: Path) -> list[Cue]:
        """The cues of `path` in order, seconds on the clock of the voice; `AudioError` naming the file when there are none or a time is wrong."""


class SubtitleWriter(ABC):
    """Writes cues to a subtitle file.

    >>> sorted(SubtitleWriter.__abstractmethods__)
    ['write']
    """

    @abstractmethod
    def write(self, cues: Sequence[Cue], path: Path) -> Path:
        """Write `path` (parent folders made) with the cues numbered from 1 in the order given and return it; `AudioError` when there are no cues or a cue ends before it starts."""


class ScriptVoiceReader(ABC):
    """Reads the voice-over of each scene from a script.

    >>> sorted(ScriptVoiceReader.__abstractmethods__)
    ['read']
    """

    @abstractmethod
    def read(self, script: Path) -> list[tuple[str, str]]:
        """`(scene name, voice-over text)` in the order they are said; `AudioError` when the table is missing."""


class SceneAligner(ABC):
    """Finds when each scene of a script is said, from the cues of the same words.

    >>> sorted(SceneAligner.__abstractmethods__)
    ['align', 'time_of']
    """

    @abstractmethod
    def align(self, scenes: Sequence[tuple[str, str]], cues: Sequence[Cue], tail: float = 0.0) -> list[SceneSpan]:
        """One span per scene, contiguous: each starts where its first word is said and ends where the next starts; the last ends at the end of the last cue
        plus `tail` seconds. `AudioError` when the words of the script and of the cues do not match."""

    @abstractmethod
    def time_of(self, phrase: str, scene_text: str, span: SceneSpan, cues: Sequence[Cue]) -> float:
        """The second (voice clock) at which `phrase`, which must occur in `scene_text`, is said; `AudioError` when it does not occur."""
