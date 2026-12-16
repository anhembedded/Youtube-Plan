"""VK-178: the pictures do not all move the same way (`BP-08` section 3)."""
from __future__ import annotations

from ..contracts.timeline_rules import TimelineRule
from ..models.finding import Finding
from ..models.timeline_view import TimelineView
from .timeline_finding import timeline_finding

__all__ = ["CameraMixRule"]

_FEW = 5      # fewer picture clips than this have no mix to judge


class CameraMixRule(TimelineRule):
    """When the timeline has at least five picture clips with a frame, more than `share` of them zooming in is one finding (`LINT-CAMERA-MIX`). A footage clip has no camera and is not counted.

    >>> CameraMixRule(0.45, "warning").code
    'LINT-CAMERA-MIX'
    """

    def __init__(self, share: float, severity: str) -> None:
        self._share, self._severity = share, severity

    @property
    def code(self) -> str:
        return "LINT-CAMERA-MIX"

    def check(self, view: TimelineView) -> list[Finding]:
        shots = [s for s in view.pictures if s.zoom_start is not None and s.zoom_end is not None]
        zoom_in = [s for s in shots if s.zoom_end > s.zoom_start]
        if len(shots) < _FEW or len(zoom_in) / len(shots) <= self._share:
            return []
        return [timeline_finding(view, self.code, f"{len(zoom_in)} of {len(shots)} picture clips zoom in ({len(zoom_in) / len(shots):.0%}), more than {self._share:.0%}", zoom_in[0].start, zoom_in[0].pointer, self._severity,
                                 "give some clips a pan, a tilt or a zoom out")]
