"""VK-178: the music bed sits at the channel's range under the voice (`BP-08` section 5)."""
from __future__ import annotations

from ..contracts.timeline_rules import TimelineRule
from ..models.finding import Finding
from ..models.timeline_view import TimelineView
from .timeline_finding import timeline_finding

__all__ = ["BedRangeRule"]


class BedRangeRule(TimelineRule):
    """A music clip whose `below_voice_db` is written and falls outside `low` to `high` dB is a finding (`LINT-BED-DB`). It reads the level the timeline declares; the level of the mixed file is measured by
    `video-sound`. It is advice only: the hard limit of the pack (`bed_below_db`) is not changed.

    >>> BedRangeRule(8.0, 15.0, "warning").code
    'LINT-BED-DB'
    """

    def __init__(self, low: float, high: float, severity: str) -> None:
        self._low, self._high, self._severity = low, high, severity

    @property
    def code(self) -> str:
        return "LINT-BED-DB"

    def check(self, view: TimelineView) -> list[Finding]:
        return [timeline_finding(view, self.code, f"music {b.clip} sits {b.below_voice_db:g} dB under the voice, outside {self._low:g} to {self._high:g} dB", b.start, b.pointer, self._severity,
                                 f"write `below_voice_db` between {self._low:g} and {self._high:g}")
                for b in view.beds if b.below_voice_db is not None and not self._low <= b.below_voice_db <= self._high]
