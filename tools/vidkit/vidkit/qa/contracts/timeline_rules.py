"""Ports: a check on a whole timeline, and the set of them (VK-178)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models.finding import Finding
from ..models.timeline_view import TimelineView

__all__ = ["TimelineRule", "TimelineRules"]


class TimelineRule(ABC):
    """One check on the clips of a timeline, no rendering needed.

    >>> sorted(TimelineRule.__abstractmethods__)
    ['check', 'code']
    """

    @property
    @abstractmethod
    def code(self) -> str:
        """The rule id, for example `LINT-DWELL`."""

    @abstractmethod
    def check(self, view: TimelineView) -> list[Finding]:
        """Findings for this timeline; empty when it passes."""


class TimelineRules(ABC):
    """Runs a set of timeline rules.

    >>> sorted(TimelineRules.__abstractmethods__)
    ['run']
    """

    @abstractmethod
    def run(self, view: TimelineView) -> list[Finding]:
        """All findings of all rules."""
