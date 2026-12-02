"""Draws an FX-24 mark as a trimmed path: `trim` and `write_on` (VK-131)."""
from __future__ import annotations

from PIL import ImageDraw

from vidkit.core import Rect, StandardEasingResolver

from ..contracts.path_trimmer import TrimSchedule
from ..models.highlight_mark import HighlightMark
from ..models.trim_range import TrimRange
from .trim_path import TrimPath
from .trim_schedules import StaticTrim, WriteOnTrim

__all__ = ["draws_as_path", "mark_path", "mark_schedule", "draw_trimmed"]


def draws_as_path(m: HighlightMark) -> bool:
    """True when a mark asks for `trim` or `write_on` and its kind is a line or a box.

    >>> draws_as_path(HighlightMark((0, 0, 9, 9), kind="box", write_on=1.0))
    True
    """
    return (m.trim is not None or m.write_on > 0) and m.kind in ("underline", "box")


def mark_schedule(m: HighlightMark) -> TrimSchedule:
    """The visible share of a mark over time.

    >>> mark_schedule(HighlightMark((0, 0, 9, 9), write_on=2.0, ease="linear")).range_at(1.0).end
    0.5
    """
    base = TrimRange(*m.trim) if m.trim is not None else TrimRange()
    if m.write_on > 0:
        return WriteOnTrim(m.start, m.write_on, StandardEasingResolver().resolve(m.ease), base)
    return StaticTrim(base)


def mark_path(m: HighlightMark, r: Rect, k: float) -> list[tuple[float, float]]:
    """The full path of a mark in frame pixels (an underline sits a little below the box)."""
    y_off = 3 * k if m.kind == "underline" else 0.0
    return TrimPath().outline(m.kind, (r.x0, r.y0 + y_off, r.x1, r.y1 + y_off))


def draw_trimmed(d: ImageDraw.ImageDraw, m: HighlightMark, r: Rect, t: float, a: float, k: float, col) -> None:
    """Draws the visible piece of a mark's path at `t`, `a` is its visibility 0..1."""
    pts = TrimPath().trim(mark_path(m, r, k), mark_schedule(m).range_at(t))
    if len(pts) >= 2:
        d.line(pts, fill=col + (round(235 * a),), width=max(2, round((5 if m.kind == "underline" else 3) * k)), joint="curve")
