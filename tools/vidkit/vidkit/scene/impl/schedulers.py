"""The two ways of turning boundaries into frame slots."""
from __future__ import annotations

from collections.abc import Sequence

from ..contracts.scheduler import Scheduler
from ..models.errors import SceneError
from ..models.slots import Slot

__all__ = ["PerSceneRounding", "CumulativeBoundary"]


def _check(boundaries: Sequence[float], fps: int) -> None:
    if len(boundaries) < 2 or boundaries[0] != 0.0 or fps < 1:
        raise SceneError("boundaries must start at 0.0 and hold at least two values", fix="give the start of the video and the end of every scene")
    if any(b <= a for a, b in zip(boundaries, boundaries[1:])):
        raise SceneError("boundaries are not strictly increasing", fix="sort the boundaries and remove duplicates")


def _slots(lengths: list[int], boundaries: Sequence[float]) -> list[Slot]:
    out, start = [], 0
    for k, n in enumerate(lengths):
        if n < 1:
            raise SceneError(f"scene {k + 1} is shorter than one frame ({boundaries[k + 1] - boundaries[k]:.3f} s)", scene=f"scene {k + 1}",
                             fix="make the scene longer or merge it with its neighbour")
        out.append(Slot(start, n))
        start += n
    return out


class PerSceneRounding(Scheduler):
    """Each scene is `round(length x fps)` frames, as the old `run` did; the total may drift from the voice by up to half a frame per scene.

    >>> [s.frames for s in PerSceneRounding().schedule([0.0, 3.4 / 30, 6.8 / 30], 30)]
    [3, 3]
    """

    def schedule(self, boundaries: Sequence[float], fps: int) -> list[Slot]:
        _check(boundaries, fps)
        return _slots([round((b - a) * fps) for a, b in zip(boundaries, boundaries[1:])], boundaries)


class CumulativeBoundary(Scheduler):
    """Each boundary is rounded once; a length is the difference of two rounded boundaries, so the total is exactly the rounded last boundary.

    >>> [s.frames for s in CumulativeBoundary().schedule([0.0, 3.4 / 30, 6.8 / 30], 30)]
    [3, 4]
    """

    def schedule(self, boundaries: Sequence[float], fps: int) -> list[Slot]:
        _check(boundaries, fps)
        marks = [round(b * fps) for b in boundaries]
        return _slots([b - a for a, b in zip(marks, marks[1:])], boundaries)
