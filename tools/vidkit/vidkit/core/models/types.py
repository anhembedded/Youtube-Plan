"""Shared value types (contracts-lite of the walking skeleton; EPIC-009A makes them official).

Conventions: a Frame is a Pillow RGBA image with straight (not premultiplied) alpha, sRGB 8 bit, origin top-left, y down. Time is in seconds;
frame `i` is at `t = i / fps`.
"""
from __future__ import annotations

from dataclasses import dataclass

from PIL import Image

from .errors import VidkitError

__all__ = ["Frame", "Colour", "Composition", "Picture", "Theme", "MediaFacts"]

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

    def __post_init__(self) -> None:
        if self.width < 2 or self.height < 2 or self.width % 2 or self.height % 2:
            raise VidkitError(f"size {self.width}x{self.height} is not usable", fix="use an even width and height of at least 2")
        if self.fps < 1 or self.seconds <= 0 or round(self.seconds * self.fps) < 1:
            raise VidkitError(f"fps {self.fps} and length {self.seconds} s give no frame", fix="use fps of at least 1 and a length of at least one frame")

    @property
    def frames(self) -> int:
        return round(self.seconds * self.fps)

    @property
    def size(self) -> tuple[int, int]:
        return (self.width, self.height)

    def time_of(self, i: int) -> float:
        return i / self.fps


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
    """Colours and layout bands of one niche, as plain values `core` can use. Positions (`title_y`, `source_y`, `safe_*`) and the base font sizes are written
    for a frame of `reference_width` x `reference_height` pixels and are scaled to the real frame, so any frame size works (D-076).

    >>> (Theme().title_y, Theme().reference_width)
    (400, 1080)
    """
    background: Colour = (18, 22, 26)
    text: Colour = (255, 255, 255)
    stroke: Colour = (20, 20, 20)
    accent: Colour = (222, 180, 90)
    title_y: int = 400
    source_y: int = 90
    safe_left: int = 120
    safe_right: int = 960
    reference_width: int = 1080
    reference_height: int = 1920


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
