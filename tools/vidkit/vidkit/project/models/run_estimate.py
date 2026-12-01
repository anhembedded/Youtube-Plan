"""The value of a run-time estimate (D-191 3.7, VK-112)."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = ["RunEstimate"]


@dataclass(frozen=True)
class RunEstimate:
    """How long a `video-build` will take: the total in seconds, the `method` (`history` or `sample`) and the seconds of each phase (`None` for a phase the method cannot know yet).

    >>> RunEstimate(12.0, "sample", (("lint", 1.0), ("motion render", None))).to_dict()["parts"]
    {'lint': 1.0, 'motion render': None}
    """
    seconds: float
    method: str
    parts: tuple[tuple[str, float | None], ...] = ()

    def to_dict(self) -> dict[str, object]:
        """The `estimate` key of the JSON envelope: `{"seconds", "method", "parts"}`."""
        return {"seconds": round(self.seconds, 1), "method": self.method, "parts": {name: None if value is None else round(value, 2) for name, value in self.parts}}

    def line(self) -> str:
        """The line `video-build` prints before it builds."""
        unknown = [name for name, value in self.parts if value is None]
        tail = f"; not known yet: {', '.join(unknown)}" if unknown else ""
        return f"estimate: about {self.seconds:.0f} s ({self.method}){tail}"
