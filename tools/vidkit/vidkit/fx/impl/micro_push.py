"""FX-01: a slow continuous push in (CH-15)."""
from __future__ import annotations

from vidkit.core import VidkitError

from ..contracts.motion import Motion

__all__ = ["MicroPush"]


class MicroPush(Motion):
    """Zoom grows by `dz` per second (CH-15 caps it at 0.04 per second).

    >>> MicroPush(0.03).scale_at(2.0)
    1.06
    """

    def __init__(self, dz: float = 0.03) -> None:
        if not 0 <= dz <= 0.04:
            raise VidkitError(f"FX-01 push of {dz} per second is outside the channel limit (CH-15)", fix="use a dz between 0 and 0.04 per second")
        self._dz = dz

    def scale_at(self, t: float) -> float:
        return 1.0 + self._dz * t
