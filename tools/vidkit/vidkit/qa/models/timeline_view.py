"""What the timeline rules read: the clips of a timeline as plain numbers (VK-178)."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = ["BedShot", "JoinUse", "OverlayShot", "PictureShot", "TimelineView"]


@dataclass(frozen=True)
class PictureShot:
    """One clip of the `video` track in seconds of the video. `origin` is the `VA-nn` or `VF-nn` the plate comes from (`None`: not known); `crop_loss` is the share of the picture a `cover` fit cuts away and
    `zoom_start` and `zoom_end` the zoom the clip begins and ends with; the three are `None` for a clip that is not a picture with a frame (a footage clip).

    >>> PictureShot("S01", 0.0, 3.0, "PL-401", "VA-24", 0.2, 1.0, 1.2, "/tracks/0/clips/0").zoom_end
    1.2
    """
    clip: str
    start: float
    end: float
    plate: str | None
    origin: str | None
    crop_loss: float | None
    zoom_start: float | None
    zoom_end: float | None
    pointer: str


@dataclass(frozen=True)
class OverlayShot:
    """One picture of the `overlay` track made by the text-and-badge effect: how far it zooms (`dz`) and whether its own pixels move with the camera (`transparent` False).

    >>> OverlayShot("hdr-1", 0.0, 3.0, "PL-513", 0.0, True, "/tracks/1/clips/0").dz
    0.0
    """
    clip: str
    start: float
    end: float
    plate: str | None
    dz: float
    transparent: bool
    pointer: str


@dataclass(frozen=True)
class JoinUse:
    """A join of two clips of the `video` track that names its transition: `fx` is the permanent effect code.

    >>> JoinUse("S02", "FX-11", 0.35, "/tracks/0/clips/1").fx
    'FX-11'
    """
    clip: str
    fx: str
    seconds: float
    pointer: str


@dataclass(frozen=True)
class BedShot:
    """One music clip of the `bgm` track: how many dB below the voice it is declared to sit (`None`: not written).

    >>> BedShot("bgm-1", 0.0, 25.0, 9.0, "/tracks/3/clips/0").below_voice_db
    9.0
    """
    clip: str
    start: float
    end: float
    below_voice_db: float | None
    pointer: str


@dataclass(frozen=True)
class TimelineView:
    """The timeline of a video as the rules read it: the `file` it came from, whether the frame is `portrait`, the picture clips, the overlay pictures, the named joins and the music clips.

    >>> TimelineView("timeline.json", True, (), (), (), ()).portrait
    True
    """
    file: str
    portrait: bool
    pictures: tuple[PictureShot, ...]
    overlays: tuple[OverlayShot, ...]
    joins: tuple[JoinUse, ...]
    beds: tuple[BedShot, ...]
