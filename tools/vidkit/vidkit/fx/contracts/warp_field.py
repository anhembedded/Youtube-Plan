"""Contract for a displacement field that bends a picture (VK-136, D-199 section 3.9)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from PIL import Image

__all__ = ["MeshWarper", "WarpField"]


class WarpField(ABC):
    """How far content moves at each point: frame shares in, frame shares out.

    >>> WarpField.displacement.__name__
    'displacement'
    """

    @abstractmethod
    def displacement(self, x: float, y: float, t: float) -> tuple[float, float]:
        """`(dx, dy)` in frame shares that the content at `(x, y)` is moved by at scene time `t`."""

    @abstractmethod
    def describe(self) -> str:
        """The field in one line, for `--info`."""


class MeshWarper(ABC):
    """Bends a picture by a field, scaled by `amount` (0 leaves it alone).

    >>> MeshWarper.apply.__name__
    'apply'
    """

    @property
    @abstractmethod
    def grid(self) -> int:
        """Cells on each side of the warp mesh."""

    @abstractmethod
    def apply(self, image: Image.Image, field: WarpField, t: float, amount: float = 1.0) -> Image.Image:
        """The warped copy of `image` at scene time `t`."""
