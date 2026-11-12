"""FX-01: a slow continuous push in."""
from __future__ import annotations

from vidkit.core import VidkitError

from ..contracts.motion import Motion

__all__ = ["MicroPush"]


class MicroPush(Motion):
    """Zoom grows by `dz` per second (negative `dz` pulls out). The tool sets no ceiling: a channel that wants one passes `max_dz` (its niche pack does, D-077).

    >>> MicroPush(0.03).scale_at(2.0)
    1.06
    """

    fx_id = "FX-01"
    title = "Micro push"

    def __init__(self, dz: float = 0.03, max_dz: float | None = None) -> None:
        if max_dz is not None and abs(dz) > max_dz:
            raise VidkitError(f"FX-01 push of {dz} per second is above the limit of {max_dz}", fix=f"use a dz between {-max_dz} and {max_dz} per second")
        self._dz = dz

    def scale_at(self, t: float) -> float:
        return 1.0 + self._dz * t
