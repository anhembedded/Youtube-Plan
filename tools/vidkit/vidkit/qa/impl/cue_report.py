"""Stateless readings of subtitle cues against the rubric (TX-1 to TX-3)."""
from __future__ import annotations

from collections.abc import Sequence

from ..models.review import ReviewProfile, SubtitleLine

__all__ = ["cue_problems"]


def cue_problems(cues: Sequence[SubtitleLine], profile: ReviewProfile) -> dict[str, list]:
    """The numbers (from 1) of the cues that break each limit: `fast` as `(number, characters per second)`, `long` (a line over the length), `many` (too many lines),
    `short` (too brief) and `overlap` (starts before the one before ends).

    >>> cue_problems([SubtitleLine(0.0, 0.5, ("Hi",))], ReviewProfile())["short"]
    [1]
    """
    out: dict[str, list] = {"fast": [], "long": [], "many": [], "short": [], "overlap": []}
    for i, cue in enumerate(cues):
        chars, seconds = len(" ".join(cue.lines)), cue.end - cue.start
        if seconds > 0 and chars / seconds > profile.max_chars_per_second:
            out["fast"].append((i + 1, round(chars / seconds, 1)))
        if any(len(line) > profile.max_line_chars for line in cue.lines):
            out["long"].append(i + 1)
        if len(cue.lines) > profile.max_lines:
            out["many"].append(i + 1)
        if seconds < profile.min_cue_seconds:
            out["short"].append(i + 1)
        if i and cue.start < cues[i - 1].end - 0.001:
            out["overlap"].append(i + 1)
    return out
