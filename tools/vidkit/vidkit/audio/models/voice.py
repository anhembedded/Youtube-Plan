"""Values of the voice-over: pauses, sentence spans, the plan of the pauses to put back and the draft of subtitles."""
from __future__ import annotations

from dataclasses import dataclass, field

from .cue import Cue

__all__ = ["Pause", "Pauses", "PausePlan", "SentenceSpan", "SubtitleDraft"]


@dataclass(frozen=True)
class Pause:
    """A silence in a voice file, in seconds on the clock of that file.

    >>> Pause(1.0, 1.5).end
    1.5
    """
    start: float
    end: float


@dataclass(frozen=True)
class Pauses:
    """Every pause the detector found and the length of the file.

    >>> Pauses((Pause(2.0, 2.4),), 10.0).total
    10.0
    """
    gaps: tuple[Pause, ...]
    total: float


@dataclass(frozen=True)
class SentenceSpan:
    """One sentence of the script: the scene it belongs to, its words, the seconds it is said on the clock of the voice file and the pauses inside it (a comma or a colon the voice
    stops at).

    >>> SentenceSpan("SC-1", "Hello.", 0.0, 1.0).scene
    'SC-1'
    """
    scene: str
    text: str
    start: float
    end: float
    pauses: tuple[Pause, ...] = ()


@dataclass(frozen=True)
class PausePlan:
    """The silences put between sentences when a voice is cut and joined again, in seconds. The defaults are those of the old `retime_voice.py` (owner, video 07):
    `sentence_gap` between two sentences of one scene, `scene_gap` between two scenes, `before_last` before the last scene, `lead` at the start and `end` at the
    end. `drop` lists sentences to leave out by their number in the script (from 1).

    >>> PausePlan().sentence_gap
    0.45
    """
    sentence_gap: float = 0.45
    scene_gap: float = 0.85
    before_last: float = 1.1
    lead: float = 0.15
    end: float = 0.4
    drop: frozenset[int] = frozenset()

    def __post_init__(self) -> None:
        if min(self.sentence_gap, self.scene_gap, self.before_last, self.lead, self.end) < 0:
            raise ValueError("a pause cannot be negative")


@dataclass(frozen=True)
class SubtitleDraft:
    """Subtitle cues made from a voice file and the notes that ask for a listen: a sentence much longer or shorter than its words suggest, a caption read too fast.

    >>> SubtitleDraft((Cue(0.0, 1.0, "Hi"),)).notes
    ()
    """
    cues: tuple[Cue, ...]
    notes: tuple[str, ...] = field(default=())
