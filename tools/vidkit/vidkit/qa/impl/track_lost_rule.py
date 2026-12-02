"""VK-143: a layer must not hold the last place of a motion track that was lost while it is on screen (D-200)."""
from __future__ import annotations

from vidkit.scene import Scene

from ..contracts.checks import LintRule
from ..models.finding import Finding
from .timeline import items

__all__ = ["TrackLostRule"]


def _tracks(motion: object):
    """Every motion inside `motion` that knows when its path was lost (composed and parented motions are looked into)."""
    if motion is None:
        return
    if hasattr(motion, "lost_at_second"):
        yield motion
    for part in getattr(motion, "parts", ()):
        yield from _tracks(part)
    yield from _tracks(getattr(motion, "own", None))


class TrackLostRule(LintRule):
    """Reports each layer that is still drawn after the clip second its `track` was lost, with the video second that happens at; the cure is a new `video-track` box or an earlier end of the layer.

    >>> TrackLostRule().code
    'LINT-TRACK-LOST'
    """

    @property
    def code(self) -> str:
        return "LINT-TRACK-LOST"

    def check(self, scene: Scene) -> list[Finding]:
        out = []
        for item in items(scene):
            for track in _tracks(getattr(item.layer, "motion", None)):
                lost = track.lost_at_second
                if lost is None:
                    continue
                at = item.origin + max(item.layer.span[0], lost - track.origin)
                if at < item.end:
                    out.append(Finding(self.code, f"{item.layer.kind.value} layer holds still from {at:.2f} s: its track was lost there; track again from a clearer box or end the layer earlier", item.scene, at))
        return out
