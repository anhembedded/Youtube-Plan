"""Cuts subtitle cues to a stretch of the video for delivery (VK-103, D-186)."""
from __future__ import annotations

from collections.abc import Sequence

from ..contracts.speech import CueClipper
from ..models.cue import Cue
from ..models.errors import AudioError

__all__ = ["DeliveryCueClipper"]

MARKUP = ("<", "{\\", "\\N", "\\n", "\\h")    # ffmpeg's SubRip encoder rewrites these, so the track would not say what the file says


class DeliveryCueClipper(CueClipper):
    """Sorted by start; a cue outside the stretch is dropped, the others are held inside it and timed from its start; a cue of no whole millisecond is dropped;
    spaces around lines and empty lines are removed and the line breaks kept. Markup in the words is an error.

    >>> [(c.start, c.end, c.text) for c in DeliveryCueClipper().clip([Cue(1.0, 9.0, "hi")], 0.5, 2.0)]
    [(0.5, 2.0, 'hi')]
    """

    def clip(self, cues: Sequence[Cue], start: float, length: float) -> list[Cue]:
        out = []
        for cue in sorted(cues, key=lambda c: (c.start, c.end)):
            begin, end = max(cue.start - start, 0.0), min(cue.end - start, length)
            if round(end * 1000) <= round(begin * 1000):
                continue
            lines = tuple(line.strip() for line in (cue.lines or (cue.text,)) if line.strip())
            if not lines:
                continue
            self._plain(cue, lines)
            out.append(Cue(round(begin, 3), round(end, 3), " ".join(lines), lines))
        return out

    @staticmethod
    def _plain(cue: Cue, lines: tuple[str, ...]) -> None:
        bad = next((mark for mark in MARKUP for line in lines if mark in line), None)
        if bad is not None:
            raise AudioError(f"the cue at {cue.start:g} s holds the markup {bad!r}, which a subtitle track would change", fix="write the words without tags or escape codes")
