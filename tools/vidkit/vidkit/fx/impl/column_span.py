"""The columns of a frame that an effect may be confined to: "left", "right", "full" or a pair of fractions of the frame width."""
from __future__ import annotations

from vidkit.core import VidkitError

__all__ = ["column_span"]

WORDS = (("full", (0.0, 1.0)), ("left", (0.0, 0.5)), ("right", (0.5, 1.0)))


def column_span(value, effect: str) -> tuple[float, float] | None:
    """The (left, right) fractions of the frame width that `value` names, or None for None; `left` and `right` are the two halves.

    >>> column_span("right", "FX-07")
    (0.5, 1.0)
    """
    if value is None:
        return None
    if isinstance(value, str) and value in dict(WORDS):
        return dict(WORDS)[value]
    if isinstance(value, (tuple, list)) and len(value) == 2 and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in value) and 0.0 <= value[0] < value[1] <= 1.0:
        return float(value[0]), float(value[1])
    raise VidkitError(f"{effect} `column` is {value!r}", fix='write "left", "right", "full" or a pair [left, right] of fractions of the frame width with 0 <= left < right <= 1')
