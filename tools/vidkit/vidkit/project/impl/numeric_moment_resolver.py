"""Turns times written as plain seconds into scene seconds: the resolver of a timeline, which has no script to look phrases up in (VK-166)."""
from __future__ import annotations

from vidkit.audio import SceneSpan
from vidkit.core import VidkitError

from ..contracts.video_builder import MomentResolver

__all__ = ["NumericMomentResolver"]


class NumericMomentResolver(MomentResolver):
    """A number is scene seconds and `"end"` the length of the scene; a phrase (`{"say": ...}`) is an error because a timeline says its seconds itself.

    >>> r = NumericMomentResolver({"SC-V1": SceneSpan("SC-V1", 2.0, 5.0)})
    >>> (r.at("SC-V1", 1.5), r.at("SC-V1", "end"))
    (1.5, 3.0)
    """

    def __init__(self, spans: dict[str, SceneSpan]) -> None:
        self._spans = dict(spans)

    def at(self, scene: str, moment: object) -> float:
        if scene not in self._spans:
            raise VidkitError(f"the scene {scene} is not in the timeline", scene=scene, fix="use the names of the scenes the timeline made")
        if isinstance(moment, (int, float)) and not isinstance(moment, bool):
            return float(moment)
        if moment == "end":
            return self._spans[scene].end - self._spans[scene].start
        raise VidkitError(f"a time in a timeline must be a number of seconds or \"end\", got {moment!r}", scene=scene,
                          fix="write the seconds from the start of the clip; a phrase of the voice-over is not used on a timeline")
