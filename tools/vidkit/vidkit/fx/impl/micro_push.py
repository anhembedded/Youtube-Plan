"""FX-01: a slow continuous push in."""
from __future__ import annotations

from vidkit.core import VidkitError

from ..contracts.motion import Motion

__all__ = ["MicroPush"]


class MicroPush(Motion):
    """Zoom grows by `dz` per second (negative `dz` pulls out) and stops at `max_zoom` when one is given (a long shot would otherwise keep growing). The tool sets no ceiling: a channel that wants one passes `max_dz` (its niche pack does, D-077).

    >>> MicroPush(0.03).scale_at(2.0)
    1.06
    """

    fx_id = "FX-01"
    title = "Micro push"

    def __init__(self, dz: float = 0.03, max_dz: float | None = None, max_zoom: float | None = None) -> None:
        if max_dz is not None and abs(dz) > max_dz:
            raise VidkitError(f"FX-01 push of {dz} per second is above the limit of {max_dz}", fix=f"use a dz between {-max_dz} and {max_dz} per second")
        self._dz, self._max_zoom = dz, max_zoom

    def scale_at(self, t: float) -> float:
        zoom = 1.0 + self._dz * t
        return zoom if self._max_zoom is None else (min(zoom, self._max_zoom) if self._dz >= 0 else max(zoom, self._max_zoom))
