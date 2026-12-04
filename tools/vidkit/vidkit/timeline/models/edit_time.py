"""A moment of the timeline: seconds, or the start or end of another clip plus a shift (VK-163)."""
from __future__ import annotations

from dataclasses import dataclass

from .errors import TimelineError

__all__ = ["EditTime"]


@dataclass(frozen=True)
class EditTime:
    """Exactly one of `seconds` and `clip`; `edge` says which end of `clip` ("start" for `with`, "end" for `after`) and `plus` shifts it (may be negative).

    >>> EditTime(seconds=1.5).seconds
    1.5
    >>> EditTime(clip="T01", edge="end", plus=0.4).clip
    'T01'
    """
    seconds: float | None = None
    clip: str | None = None
    edge: str = "end"
    plus: float = 0.0

    def __post_init__(self) -> None:
        if (self.seconds is None) == (self.clip is None):
            raise TimelineError("a time is either seconds or a reference to a clip, not both and not neither", code="TL-05",
                                fix='write a number, or {"after": "<clip id>"}, or {"with": "<clip id>"}')
        if self.edge not in ("start", "end"):
            raise TimelineError(f"a reference edge is start or end, got {self.edge!r}", code="TL-05", fix='write "after" (end of the clip) or "with" (start of the clip)')
        if self.seconds is not None and self.seconds < 0:
            raise TimelineError(f"a time of {self.seconds} s is before the start of the video", code="TL-09", fix="write seconds of 0 or more")
