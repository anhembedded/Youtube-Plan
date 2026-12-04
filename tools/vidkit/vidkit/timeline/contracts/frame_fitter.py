"""Port: a ratio frame to a camera key (VK-164)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping

from ..models import EditFrame

__all__ = ["FrameFitter"]


class FrameFitter(ABC):
    """Fits a frame of a picture to the shape of the video frame.

    >>> FrameFitter.fit.__name__
    'fit'
    """

    @abstractmethod
    def fit(self, frame: EditFrame, picture_size: tuple[int, int], frame_size: tuple[int, int],
            subjects: Mapping[str, tuple[float, float, float, float]]) -> tuple[float, float, float]:
        """`(x, y, w)` as ratios of the picture: the centre and the width of the crop; `TL-07` when the frame does not fit the picture."""
