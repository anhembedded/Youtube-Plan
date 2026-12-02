"""Contract for multi-format 16:9 / 9:16 subject-centered reframing (VK-124, D-197)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models.intent_models import PictureMeta

__all__ = ["FormatReframer"]


class FormatReframer(ABC):
    """Computes a clamped crop box `(cx, cy, crop_w, crop_h)` in source pixels for `target_aspect`.

    >>> FormatReframer.reframe.__name__
    'reframe'
    """

    @abstractmethod
    def reframe(self, pic: PictureMeta, target_aspect: tuple[int, int],
                focus: str | None = None, file: str = "", scene: str = "") -> tuple[float, float, float, float]:
        """Return `(cx, cy, crop_w, crop_h)` clamped inside `[0..pic_w, 0..pic_h]`."""
