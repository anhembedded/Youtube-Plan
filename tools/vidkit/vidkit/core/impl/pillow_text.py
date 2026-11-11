"""The Pillow implementation of TextRenderer."""
from __future__ import annotations

from PIL import Image, ImageDraw, ImageFont

from ..contracts.text import TextRenderer
from ..models.types import Colour

__all__ = ["PillowTextRenderer"]


class PillowTextRenderer(TextRenderer):
    """Text on a transparent layer (VK-05).

    >>> layer = PillowTextRenderer().render((40, 20), "A", ImageFont.load_default(14), (20, 10), alpha=128)
    >>> (layer.size, layer.getpixel((0, 0)))
    ((40, 20), (0, 0, 0, 0))
    """

    def render(self, size: tuple[int, int], text: str, font: ImageFont.FreeTypeFont | ImageFont.ImageFont, centre: tuple[float, float],
               fill: Colour = (255, 255, 255), alpha: int = 255, stroke: Colour = (20, 20, 20), stroke_width: int = 0) -> Image.Image:
        layer = Image.new("RGBA", size, (0, 0, 0, 0))
        ImageDraw.Draw(layer).text(centre, text, font=font, fill=fill + (alpha,), anchor="mm", stroke_width=stroke_width,
                                   stroke_fill=stroke + (alpha,))
        return layer
