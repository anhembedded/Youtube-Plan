"""Finds every broken rule `TL-01..TL-14` of a resolved timeline; returns a list, never raises (VK-165, CR-2)."""
from __future__ import annotations

from collections.abc import Mapping

from ..contracts.edit_checker import EditChecker
from ..contracts.frame_fitter import FrameFitter
from ..models import EditDefaults, EditIssue, EditTimeline, PlacedClip
from . import edit_rules_shape as shape
from . import edit_rules_time as when

__all__ = ["GeometryEditChecker"]


class GeometryEditChecker(EditChecker):
    """The rules are the file's right and wrong, not the channel's taste, so none is switched on or off by a niche. `TL-05` and `TL-09` are found while resolving;
    `EditIssue.of(error)` puts them in the same list.

    >>> from .ratio_frame_fitter import RatioFrameFitter
    >>> GeometryEditChecker(RatioFrameFitter(), (1920, 1080)).check.__name__
    'check'
    """

    def __init__(self, fitter: FrameFitter, frame_size: tuple[int, int]) -> None:
        self._fitter, self._frame_size = fitter, frame_size

    def check(self, spec: EditTimeline, placed: tuple[PlacedClip, ...], lengths: Mapping[str, float],
              picture_sizes: Mapping[str, tuple[int, int]], defaults: EditDefaults) -> tuple[EditIssue, ...]:
        at = {p.clip: p for p in placed}
        found = [*shape.missing_keys(spec), *when.voice_overlap(spec, at), *when.video_gaps_and_overlaps(spec, at), *when.first_not_at_zero(spec, at),
                 *when.clip_past_end(spec, at), *when.audio_too_long(spec, at, lengths), *when.overlay_across_cut(spec, at),
                 *shape.frame_fits(spec, picture_sizes, self._frame_size, self._fitter), *shape.bed_levels(spec, defaults),
                 *shape.transitions(spec, at, defaults), *shape.camera_curve(spec, defaults)]
        return tuple(sorted(found, key=lambda i: (i.pointer, i.code, i.message)))
