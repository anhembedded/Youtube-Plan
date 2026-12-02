"""The abstractions of quality checks."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence
from pathlib import Path

from vidkit.core import Composition, DeliveryPlan, MediaFacts
from vidkit.scene import Scene

from ..models.finding import Finding
from ..models.review import CheckRow, SubtitleLine

__all__ = ["DeliveryChecker", "SubtitleExtractor", "FactsChecker", "LintRule", "Linter", "MediaProbe"]


class MediaProbe(ABC):
    """Reads facts from a media file.

    >>> sorted(MediaProbe.__abstractmethods__)
    ['facts']
    """

    @abstractmethod
    def facts(self, path: Path) -> MediaFacts:
        """Size, fps, duration and stream counts of `path`."""


class LintRule(ABC):
    """One static check on a scene, no rendering needed.

    >>> sorted(LintRule.__abstractmethods__)
    ['check', 'code']
    """

    @property
    @abstractmethod
    def code(self) -> str:
        """The rule id, for example `LINT-SOURCE-LINE`."""

    @abstractmethod
    def check(self, scene: Scene) -> list[Finding]:
        """Findings for this scene; empty when it passes."""


class Linter(ABC):
    """Runs a set of rules.

    >>> sorted(Linter.__abstractmethods__)
    ['run']
    """

    @abstractmethod
    def run(self, scene: Scene) -> list[Finding]:
        """All findings of all rules."""


class FactsChecker(ABC):
    """Checks a rendered file against the composition it came from.

    >>> sorted(FactsChecker.__abstractmethods__)
    ['check']
    """

    @abstractmethod
    def check(self, path: Path, composition: Composition) -> list[Finding]:
        """Findings for size, fps and duration; empty when the file matches."""


class SubtitleExtractor(ABC):
    """Reads the first subtitle track of a video file back as lines.

    >>> sorted(SubtitleExtractor.__abstractmethods__)
    ['extract']
    """

    @abstractmethod
    def extract(self, video: Path) -> list[SubtitleLine]:
        """Every cue of the first subtitle track, in order; an error naming the file when it cannot be read."""


class DeliveryChecker(ABC):
    """The delivery rows of a video (`DL-n`, and `VO-1`, which only a person can close).

    >>> sorted(DeliveryChecker.__abstractmethods__)
    ['rows']
    """

    @abstractmethod
    def rows(self, path: Path, facts: MediaFacts, plan: DeliveryPlan | None = None, expected: Sequence[SubtitleLine] | None = None) -> list[CheckRow]:
        """Without a plan only the container row; with one, every row, `expected` being the cues the track must hold."""
