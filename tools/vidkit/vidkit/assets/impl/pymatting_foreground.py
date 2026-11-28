"""Edge colour clean-up with `pymatting.estimate_foreground_ml` (D-174), loaded only when a cut-out is asked for."""
from __future__ import annotations

from PIL import Image

from ..contracts.matting import ForegroundEstimator
from ..models.errors import MattingUnavailable
from .rembg_alpha_predictor import INSTALL

__all__ = ["PymattingForegroundEstimator"]


class PymattingForegroundEstimator(ForegroundEstimator):
    """Multi-level foreground estimation; it only recolours pixels, it adds no content.

    >>> PymattingForegroundEstimator.__name__
    'PymattingForegroundEstimator'
    """

    def foreground(self, image: Image.Image, alpha: Image.Image) -> Image.Image:
        try:
            import numpy as np
            from pymatting import estimate_foreground_ml
        except ImportError as e:
            raise MattingUnavailable(f"edge clean-up needs pymatting and numpy, which cannot be imported: {e}", fix=INSTALL) from e
        colour = np.asarray(image.convert("RGB"), dtype=np.float64) / 255.0
        mask = np.asarray(alpha.convert("L"), dtype=np.float64) / 255.0
        found = estimate_foreground_ml(colour, mask)
        return Image.fromarray(np.clip(found * 255.0 + 0.5, 0, 255).astype(np.uint8), "RGB")
