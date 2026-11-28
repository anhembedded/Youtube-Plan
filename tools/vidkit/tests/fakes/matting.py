"""Fakes of the matting ports (VK-93) and of a motion footage clip (VK-95)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw

from vidkit.assets import AlphaPredictor, ForegroundEstimator, MattingUnavailable


class BoxAlphaPredictor(AlphaPredictor):
    """Opaque inside each box, with an optional half-transparent ring of `soft` pixels around it."""

    def __init__(self, *boxes, soft: int = 0):
        self._boxes, self._soft = boxes, soft

    def alpha(self, image):
        mask = Image.new("L", image.size, 0)
        draw = ImageDraw.Draw(mask)
        for x0, y0, x1, y1 in self._boxes:
            if self._soft:
                draw.rectangle((x0 - self._soft, y0 - self._soft, x1 - 1 + self._soft, y1 - 1 + self._soft), fill=100)
            draw.rectangle((x0, y0, x1 - 1, y1 - 1), fill=255)
        return mask


class PaintingEstimator(ForegroundEstimator):
    """Paints every pixel one colour, so a test sees whether opaque pixels were protected."""

    def __init__(self, colour=(1, 2, 3)):
        self._colour = colour

    def foreground(self, image, alpha):
        return Image.new("RGB", image.size, self._colour)


class MissingPredictor(AlphaPredictor):
    def alpha(self, image):
        raise MattingUnavailable("cutting out needs rembg", fix='python -m pip install "rembg[cpu]" pymatting numpy')
