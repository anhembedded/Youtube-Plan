"""The Pillow implementation of TextRenderer."""
from __future__ import annotations

import math
from collections.abc import Sequence

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from ..contracts.text import Font, TextRenderer
from ..models.rect import Rect
from ..models.text import TextStyle

__all__ = ["PillowTextRenderer"]

INK_ALPHA = 32            # a pixel counts as ink above this alpha
BLUR_REACH = 6.0           # a GaussianBlur of radius r changes no pixel further than this many r from a drawn pixel
PUNCTUATION = ",;:—"
PUNCTUATION_BONUS = 0.25  # of max_width, for a break after punctuation


def _size(font: Font) -> float:
    return float(getattr(font, "size", 10))


class PillowTextRenderer(TextRenderer):
    """Text on a transparent layer (VK-05), with an outline and a blurred shadow behind it.

    >>> r = PillowTextRenderer()
    >>> font = ImageFont.load_default(14)
    >>> layer = r.render((40, 20), "A", font, (20, 10), TextStyle((255, 255, 255), 128))
    >>> (layer.size, layer.getpixel((0, 0)))
    ((40, 20), (0, 0, 0, 0))
    >>> r.wrap("", font, 100)
    ['']
    """

    def render(self, size: tuple[int, int], text: str, font: Font, centre: tuple[float, float], style: TextStyle) -> Image.Image:
        return self.render_lines(size, [text], font, centre, style)

    def render_lines(self, size: tuple[int, int], lines: Sequence[str], font: Font, centre: tuple[float, float], style: TextStyle,
                     line_height: float = 1.15) -> Image.Image:
        pitch = _size(font) * line_height
        first = centre[1] - pitch * len(lines) / 2 + pitch / 2
        text = Image.new("RGBA", size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(text)
        shadow = Image.new("RGBA", size, (0, 0, 0, 0)) if style.shadow else None
        for i, line in enumerate(lines):
            xy = (centre[0], first + i * pitch)
            if style.shadow:
                s = style.shadow
                ImageDraw.Draw(shadow).text((xy[0] + s.dx, xy[1] + s.dy), line, font=font, fill=s.colour + (s.alpha,), anchor="mm",
                                            stroke_width=s.spread, stroke_fill=s.colour + (s.alpha,))
            draw.text(xy, line, font=font, fill=style.fill + (style.alpha,), anchor="mm", stroke_width=style.stroke_width,
                      stroke_fill=style.stroke + (style.alpha,))
        if shadow is None:
            return text
        if style.shadow.blur > 0:
            shadow = self._blurred(shadow, style.shadow.blur)
        shadow.alpha_composite(text)
        return shadow

    @staticmethod
    def _blurred(layer: Image.Image, radius: float) -> Image.Image:
        """GaussianBlur on the box around the drawn pixels plus a margin the blur cannot reach past, not on the whole frame (EPIC-014A): the same pixels, less work."""
        box = layer.getbbox()
        if box is None:
            return layer
        margin = math.ceil(radius * BLUR_REACH) + 2
        area = (max(0, box[0] - margin), max(0, box[1] - margin), min(layer.width, box[2] + margin), min(layer.height, box[3] + margin))
        out = Image.new("RGBA", layer.size, (0, 0, 0, 0))
        out.paste(layer.crop(area).filter(ImageFilter.GaussianBlur(radius)), area[:2])
        return out

    def wrap(self, text: str, font: Font, max_width: float, balance: bool = True) -> list[str]:
        lines = self._greedy(text, font, max_width)
        if balance and len(lines) == 2:
            return self._balanced(text.split(), font, max_width) or lines
        return lines

    @staticmethod
    def _greedy(text: str, font: Font, max_width: float) -> list[str]:
        out, current = [], ""
        for word in text.split():
            trial = (current + " " + word).strip()
            if font.getlength(trial) <= max_width or not current:
                current = trial
            else:
                out.append(current)
                current = word
        out.append(current)
        return out

    @staticmethod
    def _balanced(words: list[str], font: Font, max_width: float) -> list[str] | None:
        best = None
        for i in range(1, len(words)):
            a, b = " ".join(words[:i]), " ".join(words[i:])
            wa, wb = font.getlength(a), font.getlength(b)
            if max(wa, wb) > max_width:
                continue
            cost = abs(wa - wb) - (PUNCTUATION_BONUS * max_width if words[i - 1][-1] in PUNCTUATION else 0)
            if best is None or cost < best[0]:
                best = (cost, [a, b])
        return best[1] if best else None

    def measure(self, lines: Sequence[str], font: Font, line_height: float = 1.15) -> tuple[float, float]:
        return max((font.getlength(line) for line in lines), default=0.0), len(lines) * _size(font) * line_height

    def ink_bounds(self, layer: Image.Image) -> Rect | None:
        if hasattr(layer, "_ink_bounds"):
            return layer._ink_bounds
        if hasattr(layer, "_patch"):
            if layer._patch is None:
                layer._ink_bounds = None
                return None
            sub, (x0, y0) = layer._patch
            box = sub.getchannel("A").point(lambda v: 255 if v > INK_ALPHA else 0).getbbox()
            layer._ink_bounds = Rect(box[0] + x0, box[1] + y0, box[2] + x0, box[3] + y0) if box else None
            return layer._ink_bounds
        box = layer.getchannel("A").point(lambda v: 255 if v > INK_ALPHA else 0).getbbox()
        return Rect(*box) if box else None
