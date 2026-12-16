"""VK-178: the joins between clips are not all the same effect (`BP-08` section 3)."""
from __future__ import annotations

from ..contracts.timeline_rules import TimelineRule
from ..models.finding import Finding
from ..models.timeline_view import TimelineView
from .timeline_finding import timeline_finding

__all__ = ["JoinMixRule"]


class JoinMixRule(TimelineRule):
    """When at least `few` (the design says three) joins of the `video` track name a transition and all name the same effect, that is one finding (`LINT-JOIN-MIX`). A join with no transition is a hard cut and is not counted.

    >>> JoinMixRule("warning").code
    'LINT-JOIN-MIX'
    """

    def __init__(self, severity: str, few: int = 3) -> None:
        self._severity, self._few = severity, few

    @property
    def code(self) -> str:
        return "LINT-JOIN-MIX"

    def check(self, view: TimelineView) -> list[Finding]:
        kinds = {j.fx for j in view.joins}
        if len(view.joins) < self._few or len(kinds) != 1:
            return []
        first = view.joins[0]
        return [timeline_finding(view, self.code, f"all {len(view.joins)} named joins use {first.fx}", None, first.pointer, self._severity, "vary the transition, or leave some joins as hard cuts")]
