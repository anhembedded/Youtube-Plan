"""Shared value types (contracts-lite of the walking skeleton; EPIC-009A makes them official).

Conventions: a Frame is a Pillow RGBA image with straight (not premultiplied) alpha, sRGB 8 bit, origin top-left, y down. Time is in seconds;
frame `i` is at `t = i / fps`.
"""
from __future__ import annotations

from dataclasses import dataclass

from PIL import Image

__all__ = ["Frame", "Colour", "Composition", "Rect", "Picture", "Theme", "MediaFacts"]

Frame = Image.Image
Colour = tuple[int, int, int]


@dataclass(frozen=True)
class Composition:
    """Size, frame rate and length of a video (VK-03).

    >>> c = Composition(1080, 1920, 30, 2.0)
    >>> (c.frames, c.time_of(45), c.size)
    (60, 1.5, (1080, 1920))
    """
    width: int
    height: int
    fps: int
    seconds: float

    @property
    def frames(self) -> int:
        return round(self.seconds * self.fps)

    @property
    def size(self) -> tuple[int, int]:
        return (self.width, self.height)

    def time_of(self, i: int) -> float:
        return i / self.fps


@dataclass(frozen=True)
class Rect:
    """A rectangle in pixels with float edges.

    >>> Rect(0, 0, 10.5, 4).width
    10.5
    """
    x0: float
    y0: float
    x1: float
    y1: float

    def __post_init__(self) -> None:
        if self.x1 < self.x0 or self.y1 < self.y0:
            raise ValueError("Rect needs x1 >= x0 and y1 >= y0")

    @property
    def width(self) -> float:
        return self.x1 - self.x0

    @property
    def height(self) -> float:
        return self.y1 - self.y0


@dataclass(frozen=True)
class Picture:
    """A loaded image and the colour of its own backdrop (VK-07).

    >>> Picture(Image.new("RGBA", (4, 4)), (143, 140, 142)).backdrop
    (143, 140, 142)
    """
    image: Image.Image
    backdrop: Colour


@dataclass(frozen=True)
class Theme:
    """Colours and layout bands of one niche, as plain values `core` can use.

    >>> Theme().title_y
    400
    """
    background: Colour = (18, 22, 26)
    text: Colour = (255, 255, 255)
    stroke: Colour = (20, 20, 20)
    accent: Colour = (222, 180, 90)
    title_y: int = 400
    source_y: int = 90
    safe_left: int = 120
    safe_right: int = 960


@dataclass(frozen=True)
class MediaFacts:
    """What ffprobe says about a file.

    >>> MediaFacts(1080, 1920, 30.0, 2.0, 1, 1).duration
    2.0
    """
    width: int
    height: int
    fps: float
    duration: float
    video_streams: int
    audio_streams: int
