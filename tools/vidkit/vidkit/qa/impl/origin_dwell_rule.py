"""VK-178: one source picture is not held for too long in a row (`BP-08` section 1)."""
from __future__ import annotations

from ..contracts.timeline_rules import TimelineRule
from ..models.finding import Finding
from ..models.timeline_view import PictureShot, TimelineView
from .timeline_finding import timeline_finding

__all__ = ["OriginDwellRule"]

_JOINED = 1e-3      # seconds: two clips closer than this are one continuous run


class OriginDwellRule(TimelineRule):
    """A run of clips of the `video` track that touch and come from the same `VA-nn` picture and last more than `seconds` in all is one finding (`LINT-DWELL`). A clip of live footage (`VF-nn`) or
    of a plate whose origin is not known never counts. With `portrait_only` a landscape frame is not checked; the channel allows its long videos a longer hold.

    >>> OriginDwellRule(7.0, True, "warning").code
    'LINT-DWELL'
    """

    def __init__(self, seconds: float, portrait_only: bool, severity: str) -> None:
        self._seconds, self._portrait_only, self._severity = seconds, portrait_only, severity

    @property
    def code(self) -> str:
        return "LINT-DWELL"

    def check(self, view: TimelineView) -> list[Finding]:
        if self._portrait_only and not view.portrait:
            return []
        return [self._finding(view, run) for run in self._runs(view.pictures) if run[-1].end - run[0].start > self._seconds]

    @staticmethod
    def _runs(shots: tuple[PictureShot, ...]) -> list[list[PictureShot]]:
        runs: list[list[PictureShot]] = []
        for s in sorted(shots, key=lambda x: x.start):
            if not (s.origin or "").startswith("VA-"):
                continue
            last = runs[-1] if runs else None
            if last and last[-1].origin == s.origin and s.start - last[-1].end <= _JOINED:
                last.append(s)
            else:
                runs.append([s])
        return runs

    def _finding(self, view: TimelineView, run: list[PictureShot]) -> Finding:
        length = run[-1].end - run[0].start
        return timeline_finding(view, self.code, f"{run[0].origin} stays on screen for {length:.1f} s in a row ({len(run)} clip(s) from {run[0].clip}), more than {self._seconds:g} s", run[0].start, run[0].pointer, self._severity,
                                "cut to another picture or to live footage before the limit, or show a different part of the picture as a new clip")
