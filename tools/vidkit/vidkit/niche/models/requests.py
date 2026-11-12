"""Plain data of the niche module."""
from __future__ import annotations

from dataclasses import dataclass

from vidkit.core import CameraBox, Composition, Picture, Theme

__all__ = ["ArchivePhotoRequest", "ComparisonRequest", "MapJourneyRequest", "NicheProfile", "SingleObjectRequest", "TimelineRequest"]


@dataclass(frozen=True)
class NicheProfile:
    """The look of one niche; `project` turns it into the `Theme` that `core` uses.

    >>> NicheProfile("AMN-8", "BeVietnamPro").to_theme().title_y
    400
    """
    name: str
    font_family: str
    background: tuple[int, int, int] = (18, 22, 26)
    title_y: int = 400
    source_y: int = 90

    def to_theme(self) -> Theme:
        return Theme(background=self.background, title_y=self.title_y, source_y=self.source_y)


@dataclass(frozen=True)
class SingleObjectRequest:
    """One picture, one caption and its source, on a composition.

    >>> from PIL import Image
    >>> r = SingleObjectRequest(Picture(Image.new("RGBA", (2, 2)), (0, 0, 0)), "Hi", "The Met", Composition(10, 20, 30, 2.0))
    >>> r.source
    'The Met'
    """
    picture: Picture
    caption: str
    source: str
    composition: Composition


@dataclass(frozen=True)
class ComparisonRequest:
    """Two pictures one above the other, each with the box of the detail to compare (picture pixels); with the real width in centimetres of each box they are drawn at
    one scale and with labels a measuring line is drawn under each (FX-06).

    >>> from PIL import Image
    >>> pic = Picture(Image.new("RGBA", (2, 2)), (0, 0, 0))
    >>> ComparisonRequest(pic, pic, (0, 0, 2, 2), (0, 0, 2, 2), "The Met", Composition(10, 20, 30, 2.0)).labels is None
    True
    """
    picture_a: Picture
    picture_b: Picture
    box_a: tuple[float, float, float, float]
    box_b: tuple[float, float, float, float]
    source: str
    composition: Composition
    real_widths: tuple[float, float] | None = None
    labels: tuple[str, str] | None = None


@dataclass(frozen=True)
class MapJourneyRequest:
    """A map picture seen through a fixed camera box and a route over it through points in map-picture pixels, with a source line.

    >>> from PIL import Image
    >>> MapJourneyRequest(Picture(Image.new("RGBA", (4, 4)), (0, 0, 0)), CameraBox(0, 0, 4), ((1, 1), (3, 3)), "Natural Earth", Composition(10, 20, 30, 2.0)).source
    'Natural Earth'
    """
    picture: Picture
    box: CameraBox
    points: tuple[tuple[float, float], ...]
    source: str
    composition: Composition


@dataclass(frozen=True)
class ArchivePhotoRequest:
    """An archive photograph with a caption and the archive it came from; the source line adds `note` to say it is an archive photo.

    >>> from PIL import Image
    >>> ArchivePhotoRequest(Picture(Image.new("RGBA", (2, 2)), (0, 0, 0)), "In use", "The Met", Composition(10, 20, 30, 2.0)).caption
    'In use'
    """
    picture: Picture
    caption: str
    source: str
    composition: Composition
    note: str = "(archive photo)"      # the words that say so, in the language of the video


@dataclass(frozen=True)
class TimelineRequest:
    """A backdrop picture and a vertical timeline over it: `(heading, line)` entries from the first to the last and an optional big `(figure, caption)` (FX-15).

    >>> from PIL import Image
    >>> TimelineRequest(Picture(Image.new("RGBA", (2, 2)), (0, 0, 0)), (("a", "b"), ("c", "d")), None, "The Met", Composition(10, 20, 30, 2.0)).figure is None
    True
    """
    picture: Picture
    entries: tuple[tuple[str, str], ...]
    figure: tuple[str, str] | None
    source: str
    composition: Composition
