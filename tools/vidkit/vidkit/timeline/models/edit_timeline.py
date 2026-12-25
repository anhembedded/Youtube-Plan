"""A whole `timeline.json` as values, and the defaults the niche pack hands to the compiler (VK-162)."""
from __future__ import annotations

from dataclasses import dataclass

from .edit_clip import EditClip, EditPicture, EditTrack
from .errors import TimelineError

__all__ = ["EditDefaults", "EditTimeline"]


@dataclass(frozen=True)
class EditTimeline:
    """The file: `pictures`, the source `clips_table`, `motions`, `loudness` (pairs) and the `tracks` in stacking order.

    >>> from .edit_clip import EditClip, EditTrack
    >>> t = EditTimeline("timeline/1", (), (), (), None, (EditTrack("v", "video", (EditClip("V1", "video", duration=1.0),)),))
    >>> [c.id for c in t.clips()]
    ['V1']
    """
    schema: str
    pictures: tuple[EditPicture, ...]
    clips_table: tuple[tuple[str, str], ...]
    motions: tuple[tuple[str, object], ...]
    loudness: tuple[tuple[str, float], ...] | None
    tracks: tuple[EditTrack, ...]

    def __post_init__(self) -> None:
        kinds = [t.kind for t in self.tracks]
        if kinds.count("video") != 1 or kinds.count("voice") > 1:
            raise TimelineError("a timeline has exactly one `video` track and at most one `voice` track", code="TL-11", fix="merge the tracks of the same kind into one")
        if not next(t for t in self.tracks if t.kind == "video").clips:
            raise TimelineError("the `video` track has no clip", code="TL-11", pointer="/tracks", fix="add at least one clip to the `video` track")

    def clips(self) -> tuple[EditClip, ...]:
        """Every clip, track by track.

        >>> EditTimeline("timeline/1", (), (), (), None, (EditTrack("v", "video", (EditClip("A", "video", duration=1.0),)),)).clips()[0].id
        'A'
        """
        return tuple(c for t in self.tracks for c in t.clips)

    def picture(self, picture_id: str) -> EditPicture | None:
        """The picture with this id, or `None`.

        >>> EditTimeline("timeline/1", (EditPicture("P", "p.png"),), (), (), None, (EditTrack("v", "video", (EditClip("A", "video", duration=1.0),)),)).picture("P").file
        'p.png'
        """
        return next((p for p in self.pictures if p.id == picture_id), None)


@dataclass(frozen=True)
class EditDefaults:
    """What the niche pack decides and `timeline` must not know (code rules 9): the join when a clip names none, the named transitions, the camera curve and the music range.

    >>> d = EditDefaults("FX-11", 0.5, (("dissolve", ("FX-11", 0.5)),), "smooth", (12.0, 30.0), 22.0)
    >>> d.transition("dissolve")
    ('FX-11', 0.5)
    """
    join_fx: str
    join_seconds: float
    transitions: tuple[tuple[str, tuple[str, float]], ...]
    curve: str
    bed_below_db: tuple[float, float]
    bed_default_db: float

    def transition(self, name: str) -> tuple[str, float] | None:
        """The `(fx, seconds)` of a named transition, or `None`.

        >>> EditDefaults("FX-11", 0.5, (), "smooth", (12.0, 30.0), 22.0).transition("x") is None
        True
        """
        return (self.join_fx, 0.0) if name == "cut" else dict(self.transitions).get(name)
