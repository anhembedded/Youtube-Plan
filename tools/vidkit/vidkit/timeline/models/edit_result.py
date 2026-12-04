"""What the resolver, the checker and the compiler hand over: placed clips, issues and the compiled edit (VK-163, VK-165, VK-166)."""
from __future__ import annotations

from dataclasses import dataclass

from .errors import TimelineError

__all__ = ["CompiledEdit", "EditIssue", "PlacedClip"]


@dataclass(frozen=True)
class PlacedClip:
    """A clip with its seconds on the video: `0 <= start < end`.

    >>> PlacedClip("V1", 0.0, 2.5).end
    2.5
    """
    clip: str
    start: float
    end: float

    def __post_init__(self) -> None:
        if not 0 <= self.start < self.end:
            raise TimelineError(f"clip {self.clip} would run from {self.start:.3f} s to {self.end:.3f} s", code="TL-09",
                                fix="make the start 0 or more and the end after the start (a negative `plus` is often the cause)")


@dataclass(frozen=True)
class EditIssue:
    """One broken rule of section 4.3 of the design: its `TL-nn` code, where and how to fix it.

    >>> EditIssue("TL-02", "a gap", "/tracks/0/clips/1", "stretch the clip before").code
    'TL-02'
    """
    code: str
    message: str
    pointer: str
    fix: str

    @classmethod
    def of(cls, error: TimelineError) -> "EditIssue":
        """The issue of an error the reader, resolver or compiler raised; `TL-00` stands for a fault of the shape of the file that has no rule number (an unknown key, a wrong type).

        >>> EditIssue.of(TimelineError("bad", code="TL-05", pointer="/tracks/0", fix="fix it")).code
        'TL-05'
        """
        return cls(error.code or "TL-00", error.plain, error.pointer or "", error.fix or "")


@dataclass(frozen=True)
class CompiledEdit:
    """Plain Python data for `project`: one scene dict per `video` clip (keys of `scenes.json` plus `join` for the transition into it), `times` (per scene the
    `(layer index, offset, length)` of the layers that run on clip time), `spans` `(name, start, end)`, `voice` `(file, start, seconds, gain_db)`, `sounds`
    `(file, start, seconds, kind, level_db, fade_in, fade_out, loop)`, subtitle `lines` `(start, end, text)`, the video `seconds` and the placed `table`.

    >>> CompiledEdit((), (), (), (), (), (), 0.0, ()).seconds
    0.0
    """
    scenes: tuple[dict, ...]
    times: tuple[tuple[tuple[int, float, float], ...], ...]
    spans: tuple[tuple[str, float, float], ...]
    voice: tuple[tuple[str, float, float, float], ...]
    sounds: tuple[tuple[str, float, float, str, float, float, float, bool], ...]
    lines: tuple[tuple[float, float, str], ...]
    seconds: float
    table: tuple[PlacedClip, ...]
