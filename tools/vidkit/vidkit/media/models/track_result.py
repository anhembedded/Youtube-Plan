"""The path of one tracked region in a clip (VK-135)."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = ["TrackResult"]


@dataclass(frozen=True)
class TrackResult:
    """`samples` are `(second, x, y)` of the centre of the region in clip pixels, one per frame; `lost` are the seconds the region could not be followed
    (the centre holds its last position there); `size` is the clip's `(width, height)` in pixels.

    >>> TrackResult((100, 50), ((0.0, 10.0, 20.0), (0.1, 12.0, 20.0)), ()).samples[1][1]
    12.0
    """
    size: tuple[int, int]
    samples: tuple[tuple[float, float, float], ...]
    lost: tuple[float, ...]

    def __post_init__(self) -> None:
        if not self.samples or min(self.size) < 1:
            raise ValueError("a track needs a clip size and at least one sample")
