"""A set of timeline rules run in order."""
from __future__ import annotations

from ..contracts.timeline_rules import TimelineRule, TimelineRules
from ..models.finding import Finding
from ..models.timeline_view import TimelineView

__all__ = ["RuleSetTimelineRules"]


class RuleSetTimelineRules(TimelineRules):
    """Runs every rule in order and joins their findings.

    >>> RuleSetTimelineRules(()).run.__name__
    'run'
    """

    def __init__(self, rules: tuple[TimelineRule, ...]) -> None:
        self._rules = tuple(rules)

    def run(self, view: TimelineView) -> list[Finding]:
        return [f for rule in self._rules for f in rule.check(view)]
