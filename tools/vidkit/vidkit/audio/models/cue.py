"""A line of speech with its time."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = ["Cue", "SceneSpan"]


@dataclass(frozen=True)
class Cue:
    """One subtitle line: the words and the seconds they are said, on the clock of the voice file.

    >>> Cue(1.0, 2.5, "Look at the handle").end
    2.5
    """
    start: float
    end: float
    text: str


@dataclass(frozen=True)
class SceneSpan:
    """Where one scene of the script starts and ends on the clock of the voice file.

    >>> SceneSpan("SC-1", 0.0, 8.5).end
    8.5
    """
    name: str
    start: float
    end: float
