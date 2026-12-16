"""VK-178: a picture is not cut by the fit and again by a deep zoom (`BP-08` section 1, `MO-13`)."""
from __future__ import annotations

from ..contracts.timeline_rules import TimelineRule
from ..models.finding import Finding
from ..models.timeline_view import TimelineView
from .timeline_finding import timeline_finding

__all__ = ["DoubleCropRule"]


class DoubleCropRule(TimelineRule):
    """A picture clip that loses more than `crop_loss_min` of its area to the `cover` fit and also zooms to `warn` or more is a finding (`LINT-DOUBLE-CROP`): at `error` or more it takes the build `severity`
    (a warning unless the niche raises it), between `warn` and `error` it is always a warning.

    >>> DoubleCropRule(0.10, 1.05, 1.12, "warning").code
    'LINT-DOUBLE-CROP'
    """

    def __init__(self, crop_loss_min: float, zoom_warn: float, zoom_error: float, severity: str) -> None:
        self._loss, self._warn, self._error, self._severity = crop_loss_min, zoom_warn, zoom_error, severity

    @property
    def code(self) -> str:
        return "LINT-DOUBLE-CROP"

    def check(self, view: TimelineView) -> list[Finding]:
        found = []
        for s in view.pictures:
            if s.crop_loss is None or s.zoom_end is None or s.crop_loss <= self._loss or s.zoom_end < self._warn:
                continue
            level = self._severity if s.zoom_end >= self._error else "warning"
            found.append(timeline_finding(view, self.code, f"{s.clip} loses {s.crop_loss:.0%} of its picture to the fit and zooms to {s.zoom_end:g}: the frame is cut twice", s.start, s.pointer, level,
                                          f"use a picture that matches the frame, or keep the zoom below {self._warn:g}"))
        return found
