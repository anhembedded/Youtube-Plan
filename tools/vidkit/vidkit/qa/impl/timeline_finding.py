"""Builds the `Finding` of a timeline rule (VK-178)."""
from __future__ import annotations

from ..models.finding import Finding
from ..models.timeline_view import TimelineView

__all__ = ["timeline_finding"]


def timeline_finding(view: TimelineView, code: str, message: str, second: float | None, pointer: str, severity: str, fix: str) -> Finding:
    """A finding that names the file and the JSON pointer of the clip at fault.

    >>> timeline_finding(TimelineView("t.json", True, (), (), (), ()), "LINT-X", "m", 1.0, "/tracks/0/clips/2", "warning", "f").pointer
    't.json#/tracks/0/clips/2'
    """
    return Finding(code, message, None, second, severity, view.file, f"{view.file}#{pointer}", fix)
