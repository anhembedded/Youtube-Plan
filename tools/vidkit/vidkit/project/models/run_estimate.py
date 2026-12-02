"""The value of a run-time estimate (D-191 3.7, D-195, VK-112)."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = ["RunEstimate"]


@dataclass(frozen=True)
class RunEstimate:
    """How long a `video-build` will take: the total in seconds (`None` when there is no estimate), the `method` (`history`, or `none` when no earlier build matches) and the seconds of each phase.

    >>> RunEstimate(12.0, "history", (("lint", 1.0),)).to_dict()["parts"]
    {'lint': 1.0}
    >>> RunEstimate(None, "none").line()
    'estimate: none yet (no earlier build at this quality, encoder and frame size); the build prints the time left as it draws the frames'
    """
    seconds: float | None
    method: str
    parts: tuple[tuple[str, float], ...] = ()

    def to_dict(self) -> dict[str, object]:
        """The `estimate` key of the JSON envelope: `{"seconds", "method", "parts"}` (`seconds` is `null` for method `none`)."""
        return {"seconds": None if self.seconds is None else round(self.seconds, 1), "method": self.method, "parts": {name: round(value, 2) for name, value in self.parts}}

    def line(self) -> str:
        """The line `video-build` prints before it builds."""
        if self.seconds is None:
            return "estimate: none yet (no earlier build at this quality, encoder and frame size); the build prints the time left as it draws the frames"
        return f"estimate: about {self.seconds:.0f} s ({self.method})"
