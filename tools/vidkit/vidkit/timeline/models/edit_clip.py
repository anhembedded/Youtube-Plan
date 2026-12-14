"""One clip, one track and one picture of a `timeline.json` (VK-162)."""
from __future__ import annotations

from dataclasses import dataclass

from .edit_frame import EditFrame, check_box
from .edit_time import EditTime
from .errors import TimelineError

__all__ = ["EditClip", "EditPicture", "EditTrack", "TRACK_KINDS"]

TRACK_KINDS = ("video", "overlay", "voice", "sfx", "bgm")


@dataclass(frozen=True)
class EditClip:
    """A clip with its own `id`. `layer` is the pairs of one `scenes.json` layer kept as written; `transition` is a pack name or `(fx, seconds)`.

    >>> EditClip("V1", "video", picture="MF-01", duration=3.0).id
    'V1'
    """
    id: str
    kind: str
    start: EditTime | None = None
    end: EditTime | None = None
    duration: float | str | None = None
    picture: str | None = None
    frame: EditFrame | None = None
    move: EditFrame | None = None
    layer: tuple[tuple[str, object], ...] | None = None
    audio: str | None = None
    sound: str | None = None
    text: str | None = None
    subtitle: bool = True
    source: str | None = None
    gain_db: float | None = None
    below_voice_db: float | None = None
    fade_in: float | None = None
    fade_out: float | None = None
    loop: bool = False
    transition: str | tuple[str, float] | None = None
    pointer: str = ""

    def __post_init__(self) -> None:
        if self.kind not in TRACK_KINDS:
            raise TimelineError(f"clip {self.id} has kind {self.kind!r}", code="TL-11", pointer=self.pointer or None, fix=f"use one of {', '.join(TRACK_KINDS)}")
        if self.end is not None and self.duration is not None:
            raise TimelineError(f"clip {self.id} has both `end` and `duration`", code="TL-11", pointer=self.pointer or None, fix="keep `end` or `duration`")

    def layer_dict(self) -> dict:
        """The layer as a new dict (the clip is never changed).

        >>> EditClip("O1", "overlay", layer=(("fx", "FX-22"),)).layer_dict()
        {'fx': 'FX-22'}
        """
        return dict(self.layer or ())


@dataclass(frozen=True)
class EditTrack:
    """A named track of one kind; the order of tracks is the order of stacking.

    >>> EditTrack("voice", "voice", ()).kind
    'voice'
    """
    name: str
    kind: str
    clips: tuple[EditClip, ...]


@dataclass(frozen=True)
class EditPicture:
    """A picture by id: its file (relative to the timeline file), its subjects as ratio boxes and its tone as written in `picture_tones`.

    >>> EditPicture("MF-01", "a.jpg", (("gemma", (0.3, 0.1, 0.7, 0.9)),)).subject("gemma")
    (0.3, 0.1, 0.7, 0.9)
    """
    id: str
    file: str
    subjects: tuple[tuple[str, tuple[float, float, float, float]], ...] = ()
    tone: tuple[tuple[str, object], ...] | None = None

    def __post_init__(self) -> None:
        for _, box in self.subjects:
            check_box(box)

    def subject(self, name: str) -> tuple[float, float, float, float] | None:
        """The ratio box of subject `name`, or `None`.

        >>> EditPicture("P", "p.png").subject("x") is None
        True
        """
        return dict(self.subjects).get(name)
