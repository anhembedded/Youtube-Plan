"""Stateless readers the parser shares: a typed value at a JSON pointer, a key check with a near-match hint (VK-162)."""
from __future__ import annotations

import difflib
from collections.abc import Iterable, Mapping

from ..models import EditFrame, EditTime, TimelineError, check_box, FRAME_KEYS, REF_KEYS

__all__ = ["number", "only_keys", "read_box", "read_frame", "read_time", "string", "truth"]


def only_keys(data: object, allowed: Iterable[str], pointer: str, what: str) -> Mapping:
    """`data` when it is an object with only `allowed` keys; otherwise a `TimelineError` with a near match.

    >>> only_keys({"a": 1}, ("a",), "/x", "clip")["a"]
    1
    """
    if not isinstance(data, Mapping):
        raise TimelineError(f"{what} must be an object", pointer=pointer, fix="write it as {...}")
    allowed = tuple(allowed)
    for key in data:
        if key not in allowed:
            near = difflib.get_close_matches(str(key), allowed, n=1)
            hint = f" (did you mean `{near[0]}`?)" if near else ""
            raise TimelineError(f"{what} has an unknown key `{key}`{hint}", pointer=f"{pointer}/{key}", fix=f"use one of: {', '.join(allowed)}")
    return data


def number(value: object, pointer: str, what: str) -> float:
    """`value` as a float; a string or a boolean is an error.

    >>> number(2, "/x", "zoom")
    2.0
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TimelineError(f"{what} must be a number, got {value!r}", pointer=pointer, fix="write a number")
    return float(value)


def string(value: object, pointer: str, what: str) -> str:
    """`value` when it is a non-empty string.

    >>> string("a", "/x", "id")
    'a'
    """
    if not isinstance(value, str) or not value:
        raise TimelineError(f"{what} must be a non-empty string, got {value!r}", pointer=pointer, fix="write text between quotes")
    return value


def truth(value: object, pointer: str, what: str) -> bool:
    """`value` when it is `true` or `false`.

    >>> truth(True, "/x", "loop")
    True
    """
    if not isinstance(value, bool):
        raise TimelineError(f"{what} must be true or false, got {value!r}", pointer=pointer, fix="write true or false")
    return value


def read_box(value: object, pointer: str) -> tuple[float, float, float, float]:
    """A ratio box `[x0, y0, x1, y1]`; `TL-07` when it is not inside the picture.

    >>> read_box([0, 0, 0.5, 1], "/b")
    (0.0, 0.0, 0.5, 1.0)
    """
    if not isinstance(value, (list, tuple)) or len(value) != 4:
        raise TimelineError("a box is four numbers [x0, y0, x1, y1]", code="TL-07", pointer=pointer, fix="write [x0, y0, x1, y1] as ratios of the picture")
    box = tuple(number(v, f"{pointer}/{i}", "a box value") for i, v in enumerate(value))
    try:
        check_box(box)
    except TimelineError as exc:
        raise exc.at(pointer) from exc
    return box


def read_time(value: object, pointer: str) -> EditTime:
    """A moment: seconds, or `{"after": id, "plus": s}` (end of a clip), or `{"with": id, "plus": s}` (start of a clip).

    >>> read_time({"after": "T1", "plus": 0.5}, "/t").clip
    'T1'
    """
    if isinstance(value, Mapping):
        only_keys(value, REF_KEYS, pointer, "a reference")
        if ("after" in value) == ("with" in value):
            raise TimelineError("a reference has exactly one of `after` and `with`", code="TL-05", pointer=pointer, fix='write {"after": "<clip id>"} or {"with": "<clip id>"}')
        edge = "end" if "after" in value else "start"
        target = string(value["after" if edge == "end" else "with"], f"{pointer}/{'after' if edge == 'end' else 'with'}", "a clip id")
        plus = number(value["plus"], f"{pointer}/plus", "plus") if "plus" in value else 0.0
        return EditTime(clip=target, edge=edge, plus=plus)
    seconds = number(value, pointer, "a time")
    try:
        return EditTime(seconds=seconds)
    except TimelineError as exc:
        raise exc.at(pointer) from exc


def read_frame(value: object, pointer: str) -> EditFrame:
    """A frame or move: `box` or `focus`, `zoom`, `anchor`.

    >>> read_frame({"focus": "gemma", "zoom": 1.2}, "/f").focus
    'gemma'
    """
    data = only_keys(value, FRAME_KEYS, pointer, "a frame")
    try:
        return EditFrame(read_box(data["box"], f"{pointer}/box") if "box" in data else None,
                         string(data["focus"], f"{pointer}/focus", "focus") if "focus" in data else None,
                         number(data["zoom"], f"{pointer}/zoom", "zoom") if "zoom" in data else None,
                         string(data["anchor"], f"{pointer}/anchor", "anchor") if "anchor" in data else None)
    except TimelineError as exc:
        raise exc.at(pointer) from exc
