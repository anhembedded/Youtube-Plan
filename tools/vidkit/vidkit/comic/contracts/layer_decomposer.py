"""Abstract MasterFrame layer decomposer contract for `vidkit.comic` (VK-157)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.core import Picture

from ..models import MasterFrameSpec

__all__ = ["LayerDecomposer"]


class LayerDecomposer(ABC):
    """Splits a cohesive MasterFrame `Picture` into an inpainted background plate and RGBA cutouts.

    >>> sorted(LayerDecomposer.__abstractmethods__)
    ['decompose']
    """

    @abstractmethod
    def decompose(
        self,
        base: Picture,
        spec: MasterFrameSpec,
        masks: dict[str, Picture],
    ) -> tuple[Picture, tuple[Picture, ...]]:
        """Return `(inpainted_bg_plate, fg_cutout_layers)` deterministically from `base`, `spec`, and `masks`."""
