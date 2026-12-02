"""Value object: one pin of a mesh warp (VK-136, D-199 section 3.9)."""
from __future__ import annotations

from dataclasses import dataclass

from vidkit.core import VidkitError

__all__ = ["WarpPin"]


@dataclass(frozen=True)
class WarpPin:
    """The picture point at `at` is pulled to `to`; both are shares of the frame, 0 to 1.

    >>> WarpPin((0.5, 0.5), (0.6, 0.5)).to
    (0.6, 0.5)
    """
    at: tuple[float, float]
    to: tuple[float, float]

    def __post_init__(self) -> None:
        if not all(0.0 <= v <= 1.0 for v in (*self.at, *self.to)):
            raise VidkitError(f"warp pin {self.at} -> {self.to} is outside the frame", fix="write pins as `{at: [x, y], to: [x, y]}` with every number between 0 and 1")
