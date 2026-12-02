"""The abstractions of the video review: measuring, grabbing frames, the checks and the contact sheets."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence
from pathlib import Path

from PIL import Image

from ..models.review import CheckRow, Levels, Sheets, SubtitleLine

__all__ = ["FrameGrabber", "MediaMeter", "SheetMaker", "VideoChecks"]


class MediaMeter(ABC):
    """Measures a rendered video file (the only part of the review that runs a media tool).

    >>> sorted(MediaMeter.__abstractmethods__)
    ['black', 'freeze', 'levels', 'levels_between', 'luma', 'mean_between', 'silence']
    """

    @abstractmethod
    def levels(self, path: Path) -> Levels:
        """Integrated loudness, loudness range and peak of the audio; `MediaError` naming the file when it cannot be measured."""

    @abstractmethod
    def levels_between(self, path: Path, start: float, end: float) -> Levels:
        """Integrated loudness, loudness range and sample peak of the audio between `start` and `end` seconds of the file (`video-sound` reads a scene this way, VK-110)."""

    @abstractmethod
    def mean_between(self, path: Path, start: float, end: float) -> float | None:
        """The mean volume (`volumedetect`, dB) of the audio between `start` and `end` seconds, the kind of number the music bed is planned with; `None` when the stretch is silent (the filter reports about -91 dB for zeros)."""

    @abstractmethod
    def black(self, path: Path, seconds: float, picture: float) -> list[tuple[float, float]]:
        """`(start, end)` of every stretch of black frames at least `seconds` long."""

    @abstractmethod
    def freeze(self, path: Path, seconds: float, noise: float) -> list[tuple[float, float | None]]:
        """`(start, length)` of every frozen picture at least `seconds` long (`length` is `None` when it runs to the end)."""

    @abstractmethod
    def silence(self, path: Path, seconds: float, noise_db: float) -> list[tuple[float, float | None]]:
        """`(start, end)` of every silence at least `seconds` long (`end` is `None` when it runs to the end)."""

    @abstractmethod
    def luma(self, path: Path) -> tuple[list[float], list[float]]:
        """For every frame in order: the mean luma (0 to 255) and the mean absolute luma change from the frame before."""


class FrameGrabber(ABC):
    """Takes one frame out of a video file.

    >>> sorted(FrameGrabber.__abstractmethods__)
    ['grab']
    """

    @abstractmethod
    def grab(self, path: Path, second: float, width: int) -> Image.Image | None:
        """The frame at `second`, scaled to `width` pixels wide with its height in proportion; `None` when the picture has no frame there (a video stream shorter than the
        file); an error naming the file when the tool fails."""

    def grab_many(self, path: Path, seconds: Sequence[float], width: int) -> list[Image.Image | None]:
        """One frame per second asked, in the same order and each as `grab` gives it; a grabber that can take them in one run overrides this (EPIC-014B).

        >>> FrameGrabber.grab_many.__name__
        'grab_many'
        """
        return [self.grab(path, s, width) for s in seconds]


class VideoChecks(ABC):
    """The numbered checks of a rendered video: the same IDs as the `review-video` rubric.

    >>> sorted(VideoChecks.__abstractmethods__)
    ['rows']
    """

    @abstractmethod
    def rows(self, path: Path, seconds: float, fps: float, cues: Sequence[SubtitleLine] | None = None) -> list[CheckRow]:
        """One row per check, in the order of the rubric; subtitle rows (`TX-n`) only when `cues` is given."""


class SheetMaker(ABC):
    """Draws contact sheets: many frames of one video on a page, each labelled with its second.

    >>> sorted(SheetMaker.__abstractmethods__)
    ['make', 'tile']
    """

    @abstractmethod
    def make(self, path: Path, times: Sequence[float], out: Path) -> Sheets:
        """Write the sheets (`sheet_01.png`, ...) into `out`; every time that has a frame is on exactly one sheet, a time without a frame is listed as skipped."""

    @abstractmethod
    def tile(self, frames: Sequence[tuple[str, Image.Image]], out: Path) -> Sheets:
        """Write the sheets (`sheet_01.png`, ...) into `out` from frames already in hand, each under its own label; `make` takes its frames from a video file and calls this (D-191 3.1)."""
