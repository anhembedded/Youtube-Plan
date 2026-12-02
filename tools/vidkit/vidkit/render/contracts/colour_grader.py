"""Contract for applying a niche colour look at encode time (VK-116, D-197)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

__all__ = ["ColourGrader"]


class ColourGrader(ABC):
    """Grades a rendered video file with a 3D LUT or colour balance curve.

    >>> ColourGrader.grade_video.__name__
    'grade_video'
    """

    @abstractmethod
    def grade_video(self, src: Path, dst: Path, look: str,
                    lut_path: Path | None = None, temp: float = 0.0, contrast: float = 1.0) -> None:
        """Write graded video from `src` to `dst`; raises VidkitError on failure."""
