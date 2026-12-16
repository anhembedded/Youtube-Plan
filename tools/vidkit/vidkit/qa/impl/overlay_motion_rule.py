"""VK-178: text and badges do not move with the camera (`BP-08` section 2)."""
from __future__ import annotations

from ..contracts.timeline_rules import TimelineRule
from ..models.finding import Finding
from ..models.timeline_view import TimelineView
from .timeline_finding import timeline_finding

__all__ = ["OverlayMotionRule"]


class OverlayMotionRule(TimelineRule):
    """A picture of the `overlay` track that zooms (`dz` not 0) or is not transparent is a finding (`LINT-TEXT-MOTION`): a label that drifts with the camera is hard to read and looks like a defect.

    >>> OverlayMotionRule("warning").code
    'LINT-TEXT-MOTION'
    """

    def __init__(self, severity: str) -> None:
        self._severity = severity

    @property
    def code(self) -> str:
        return "LINT-TEXT-MOTION"

    def check(self, view: TimelineView) -> list[Finding]:
        found = []
        for o in view.overlays:
            if o.dz == 0 and o.transparent:
                continue
            why = f"zooms (dz {o.dz:g})" if o.dz != 0 else "is not transparent"
            found.append(timeline_finding(view, self.code, f"overlay {o.clip} ({o.plate or 'no plate'}) {why}: text and badges must stay still", o.start, o.pointer, self._severity,
                                          'write "dz": 0 and "transparent": true on the overlay, and keep the camera move on the picture below'))
        return found
