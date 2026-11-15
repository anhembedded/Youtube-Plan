"""One moving track of a tactical chart (FX-18)."""
from __future__ import annotations

from dataclasses import dataclass

from vidkit.core import Colour, VidkitError

__all__ = ["TRACK_KINDS", "Track"]

TRACK_KINDS = ("trail", "shot")


@dataclass(frozen=True)
class Track:
    """What moves along `points` (picture pixels) from the scene second `start` to `until`. A `trail` is a line that grows behind a dot (a ship); a `shot` is a short bright
    piece that runs along the points and fades `linger` seconds after it arrives (a torpedo, a shell). `tail` is the share of the length a shot shows behind its head.
    `colour` is `None` for the theme accent; `width` and `head` (the dot radius, 0 for none) are in pixels of the theme's reference frame.

    >>> Track(((0, 0), (10, 10)), 1.0, 3.0).kind
    'trail'
    """
    points: tuple[tuple[float, float], ...]
    start: float
    until: float
    kind: str = "trail"
    colour: Colour | None = None
    width: float = 5.0
    head: float = 8.0
    linger: float = 2.0
    tail: float = 0.35

    def __post_init__(self) -> None:
        if len(self.points) < 2:
            raise VidkitError(f"FX-18: a track needs at least two points, got {len(self.points)}", fix="give `points` as [[x, y], [x, y], ...] in picture pixels")
        if not self.until > self.start >= 0:
            raise VidkitError(f"FX-18: a track must end after it starts, got {self.start} to {self.until}", fix="write `start` and `until` as scene seconds with until after start")
        if self.kind not in TRACK_KINDS or self.width <= 0 or self.head < 0 or self.linger < 0 or not 0 < self.tail <= 1:
            raise VidkitError(f"FX-18: a track needs a kind of {' or '.join(TRACK_KINDS)}, a width above 0, a head and linger of 0 or more and a tail above 0 and at most 1, got kind {self.kind!r}, "
                              f"width {self.width}, head {self.head}, linger {self.linger}, tail {self.tail}", fix='use "kind": "trail", "width": 5, "head": 8, "linger": 2, "tail": 0.35')
