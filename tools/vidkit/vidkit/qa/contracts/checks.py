"""The abstractions of quality checks."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from vidkit.core import Composition, MediaFacts
from vidkit.scene import Scene

from ..models.finding import Finding

__all__ = ["FactsChecker", "LintRule", "Linter", "MediaProbe"]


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
