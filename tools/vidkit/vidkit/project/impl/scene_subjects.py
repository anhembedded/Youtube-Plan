"""Reads the `subjects` table of a scene file: the main subject of each picture, in picture pixels (VK-108)."""
from __future__ import annotations

from typing import Any

from ..models.scene_model import Diagnostic

__all__ = ["parse_subjects"]


def parse_subjects(raw: Any, pictures: dict, file: str, diags: list[Diagnostic]) -> dict[str, tuple[tuple[float, float, float, float], ...]]:
    """`subjects`: `{"VA-01": [[x0, y0, x1, y1], ...]}`, pixels of the picture (percentages are not accepted); a box that is not four numbers with `x0 < x1` and `y0 < y1`, or a VA id not in `pictures`, is an error."""
    out: dict[str, tuple[tuple[float, float, float, float], ...]] = {}
    if not isinstance(raw, dict):
        diags.append(Diagnostic("error", file, None, None, "subjects", "`subjects` must be an object", 'write {"VA-01": [[x0, y0, x1, y1]]}'))
        return out
    for va, boxes in raw.items():
        if va not in pictures:
            diags.append(Diagnostic("error", file, None, None, "subjects", f"`subjects` names {va!r}, which is not in `pictures`", "use a VA id of the `pictures` table"))
            continue
        good = []
        for box in boxes if isinstance(boxes, list) else [None]:
            ok = isinstance(box, list) and len(box) == 4 and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in box) and box[0] < box[2] and box[1] < box[3]
            if not ok:
                diags.append(Diagnostic("error", file, None, None, "subjects", f"`subjects[{va!r}]` has a box that is not [x0, y0, x1, y1] in pixels with x0 < x1 and y0 < y1: {box!r}", "write each box as four pixel numbers of the picture"))
                continue
            good.append(tuple(float(v) for v in box))
        out[va] = tuple(good)
    return out
