"""Values of the pacing of a voice: marks in the script, the rules of a niche, and the report (VK-65)."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = ["PacingFinding", "PacingReport", "PacingRules", "PauseMark", "SceneStats"]

KINDS = ("short", "medium", "long", "silence")


@dataclass(frozen=True)
class PauseMark:
    """A pause the editor wants after the `after_word`-th word of a scene (`short`, `medium`, `long` or `silence`), written in the script as a bracketed tag.

    >>> PauseMark("SC-1", 12, "long").kind
    'long'
    """
    scene: str
    after_word: int
    kind: str

    def __post_init__(self) -> None:
        if self.kind not in KINDS or self.after_word < 0:
            raise ValueError(f"a pause mark needs a kind of {', '.join(KINDS)} and a word count of 0 or more")


@dataclass(frozen=True)
class PacingRules:
    """What a niche counts as a good pace: the seconds of each kind of pause as `(from, to)`, the longest stretch of speech without a breath, and the gap that ends a stretch.
    The numbers are test values to be tuned by ear (D-076); the tool has no taste of its own.

    >>> PacingRules().medium
    (0.8, 1.6)
    """
    short: tuple[float, float] = (0.3, 0.8)
    medium: tuple[float, float] = (0.8, 1.6)
    long: tuple[float, float] = (1.6, 3.5)
    silence: tuple[float, float] = (2.5, 8.0)
    longest_speech: float = 25.0
    run_break: float = 0.8
    syllables_per_second: float = 3.8  # test values to be tuned by ear, D-180
    lead: float = 0.5  # test values to be tuned by ear, D-180
    scene_gap: float = 1.0  # test values to be tuned by ear, D-180

    def range_of(self, kind: str) -> tuple[float, float]:
        return getattr(self, kind)


@dataclass(frozen=True)
class PacingFinding:
    """Something to look at or listen to again: a code (`PACE-SHORT`, `PACE-LONG`, `PACE-RUN`, `PACE-MARK`), the scene, the second on the clock of the voice, and what to do.

    >>> PacingFinding("PACE-RUN", "SC-1", 12.0, "no breath for 31 s").code
    'PACE-RUN'
    """
    code: str
    scene: str
    second: float
    message: str


@dataclass(frozen=True)
class SceneStats:
    """One scene in numbers: its seconds, the breaths in it (gaps of at least `run_break`), the breaths a minute, and its longest stretch of speech in seconds.

    >>> SceneStats("SC-1", 60.0, 6, 6.0, 14.0).breaths
    6
    """
    scene: str
    seconds: float
    breaths: int
    per_minute: float
    longest_run: float


@dataclass(frozen=True)
class PacingReport:
    """The numbers of every scene and the findings, in the order of the voice.

    >>> PacingReport((), ()).findings
    ()
    """
    stats: tuple[SceneStats, ...]
    findings: tuple[PacingFinding, ...]
