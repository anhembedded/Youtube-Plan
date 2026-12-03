"""The abstract readers of subtitles and of the voice-over of a script, and the aligner between them (VK-24, VK-10)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence
from pathlib import Path

from ..models.cue import Cue, SceneSpan

__all__ = ["CueClipper", "SceneAligner", "ScriptVoiceReader", "SubtitleReader", "SubtitleWriter"]


class SubtitleReader(ABC):
    """Reads a subtitle file into cues.

    >>> sorted(SubtitleReader.__abstractmethods__)
    ['read']
    """

    @abstractmethod
    def read(self, path: Path) -> list[Cue]:
        """The cues of `path` in order, seconds on the clock of the voice; `AudioError` naming the file when there are none or a time is wrong."""


class CueClipper(ABC):
    """Cuts the cues of a voice to one stretch of the video, ready to be delivered.

    >>> sorted(CueClipper.__abstractmethods__)
    ['clip']
    """

    @abstractmethod
    def clip(self, cues: Sequence[Cue], start: float, length: float) -> list[Cue]:
        """The cues heard between `start` and `start + length`, in time order, timed from `start`; empty when none is left."""


class SubtitleWriter(ABC):
    """Writes cues to a subtitle file.

    >>> sorted(SubtitleWriter.__abstractmethods__)
    ['write']
    """

    @abstractmethod
    def write(self, cues: Sequence[Cue], path: Path, keep_lines: bool = False) -> Path:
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
    def time_of(self, phrase: str, scene_text: str, span: SceneSpan, cues: Sequence[Cue], end: bool = False) -> float:
        """The second (voice clock) at which `phrase`, which must occur in `scene_text`, starts being said, or with `end` the second its last word is done; `AudioError` when it does not occur."""
