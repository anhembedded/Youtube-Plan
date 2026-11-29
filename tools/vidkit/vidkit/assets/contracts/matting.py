"""The ports of the artifact cut-out (VK-93): a mask model, an edge colour estimator, the cut-out itself and the sheet a person checks."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence
from pathlib import Path

from PIL import Image

from ..models.matting import Cutout, CutoutSettings

__all__ = ["AlphaPredictor", "ArtifactMatter", "CutoutSheet", "ForegroundEstimator"]


class AlphaPredictor(ABC):
    """Says how much of each pixel belongs to the object.

    >>> sorted(AlphaPredictor.__abstractmethods__)
    ['alpha']
    """

    @abstractmethod
    def alpha(self, image: Image.Image) -> Image.Image:
        """An `L` mask of the size of the RGB `image`: 255 object, 0 background."""


class ForegroundEstimator(ABC):
    """Finds the object's own colour in half-transparent edge pixels.

    >>> sorted(ForegroundEstimator.__abstractmethods__)
    ['foreground']
    """

    @abstractmethod
    def foreground(self, image: Image.Image, alpha: Image.Image) -> Image.Image:
        """An RGB picture of the size of `image` with the background colour taken out of the edge pixels."""


class ArtifactMatter(ABC):
    """Cuts one museum object out of its photograph without changing any fully opaque pixel; it never paints new content (D-113, D-174).

    >>> sorted(ArtifactMatter.__abstractmethods__)
    ['cut']
    """

    @abstractmethod
    def cut(self, image: Image.Image, settings: CutoutSettings) -> Cutout:
        """The cut-out of `image`; an empty mask or a changed opaque pixel is an `AssetError`."""


class CutoutSheet(ABC):
    """A picture that puts each source next to its cut-out, so a person can see leftovers and holes before the cut-out is used.

    >>> sorted(CutoutSheet.__abstractmethods__)
    ['write']
    """

    @abstractmethod
    def write(self, rows: Sequence[tuple[str, Path, Path, tuple[str, ...]]], out: Path, background: tuple[int, int, int]) -> Path:
        """Write the sheet of `rows` (`name, source file, cut-out file, warnings`) to `out`; `background` is the dark card behind the third column."""
