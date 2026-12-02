"""Value object: one anchor of a time map (VK-134, D-199 section 3.7)."""
from __future__ import annotations

from dataclasses import dataclass

from vidkit.core import VidkitError

__all__ = ["TimeMapPoint"]


@dataclass(frozen=True)
class TimeMapPoint:
    """At `out` seconds into the layer the clip shows its own second `src`.

    >>> TimeMapPoint(1.0, 4.0).src
    4.0
    """
    out: float
    src: float

    def __post_init__(self) -> None:
        if self.out < 0 or self.src < 0:
            raise VidkitError(f"time_map point [{self.out}, {self.src}] has a negative time", fix="write each point as [seconds into the layer, seconds in the clip], both 0 or more")
