"""Contract for computing camera framing from named moves and subject boxes."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models.intent_models import IntentPack, PictureMeta

__all__ = ["FramingPolicy"]


class FramingPolicy(ABC):
    """Computes `(cx, cy, w0, w1)` in source-image pixels for a named move.

    >>> FramingPolicy.frame.__name__
    'frame'
    """

    @abstractmethod
    def frame(self, picture: PictureMeta, move_name: str, focus: str | None,
              pack: IntentPack, pointer: str = "", scene: str = "", file: str = "") -> tuple[float, float, float, float]:
        """Return `(cx, cy, w0, w1)` in source-image pixels."""
