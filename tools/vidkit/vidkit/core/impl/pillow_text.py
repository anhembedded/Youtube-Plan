"""The Pillow implementation of TextRenderer."""
from __future__ import annotations

import math
from collections.abc import Sequence

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from ..contracts.text import Font, TextRenderer
from ..models.patch import ImagePatch
from ..models.rect import Rect
from ..models.text import TextStyle

__all__ = ["PillowTextRenderer"]

INK_ALPHA = 32            # a pixel counts as ink above this alpha
BLUR_REACH = 6.0          # a GaussianBlur of radius r changes no pixel further than this many r from a drawn pixel
PUNCTUATION = ",;:—"
PUNCTUATION_BONUS = 0.25  # of max_width, for a break after punctuation


def _size(font: Font) -> float:
    return float(getattr(font, "size", 10))


class PillowTextRenderer(TextRenderer):
    """Text on an ImagePatch (VK-05, PRB-4), with an outline and a blurred shadow behind it.

    >>> r = PillowTextRenderer()
    >>> font = ImageFont.load_default(14)
    >>> patch = r.render((40, 20), "A", font, (20, 10), TextStyle((255, 255, 255), 128))
    >>> (patch.full_size, patch.getpixel((0, 0)))
    ((40, 20), (0, 0, 0, 0))
    >>> r.wrap("", font, 100)
    ['']
    """

    def render(self, size: tuple[int, int], text: str, font: Font, centre: tuple[float, float], style: TextStyle) -> ImagePatch:
        return self.render_lines(size, [text], font, centre, style)

    def render_lines(self, size: tuple[int, int], lines: Sequence[str], font: Font, centre: tuple[float, float], style: TextStyle,
                     line_height: float = 1.15) -> ImagePatch:
        if not lines or all(not line for line in lines):
            return ImagePatch(Image.new("RGBA", (0, 0)), (int(centre[0]), int(centre[1])), False, None, size)

        box_x0, box_y0, box_w, box_h, line_boxes = self._measure_patch(lines, font, centre, line_height, style)
        result_img = self._draw_patch(box_w, box_h, box_x0, box_y0, lines, font, line_boxes, style)
        raw_box = result_img.getchannel("A").point(lambda v: 255 if v > INK_ALPHA else 0).getbbox()
        ink_bounds = Rect(raw_box[0] + box_x0, raw_box[1] + box_y0, raw_box[2] + box_x0, raw_box[3] + box_y0) if raw_box else None
        return ImagePatch(result_img, (box_x0, box_y0), False, ink_bounds, size)

    @staticmethod
    def _measure_patch(lines: Sequence[str], font: Font, centre: tuple[float, float], line_height: float, style: TextStyle):
        pitch = _size(font) * line_height
        first = centre[1] - pitch * len(lines) / 2 + pitch / 2
        sw = style.stroke_width or 0
        spread = style.shadow.spread if style.shadow else 0
        extra_margin = max(sw, spread)
        if style.shadow and style.shadow.blur > 0:
            extra_margin += math.ceil(style.shadow.blur * BLUR_REACH) + 2

        min_x, min_y, max_x, max_y = float("inf"), float("inf"), float("-inf"), float("-inf")
        line_boxes = []
        for i, line in enumerate(lines):
            cx, cy = centre[0], first + i * pitch
            b = font.getbbox(line, anchor="mm") if hasattr(font, "getbbox") else (-_size(font) / 2, -_size(font) / 2, _size(font) / 2, _size(font) / 2)
            line_boxes.append((cx, cy, b))
            dx = style.shadow.dx if style.shadow else 0
            dy = style.shadow.dy if style.shadow else 0
            min_x = min(min_x, cx + b[0] - extra_margin, cx + dx + b[0] - extra_margin)
            min_y = min(min_y, cy + b[1] - extra_margin, cy + dy + b[1] - extra_margin)
            max_x = max(max_x, cx + b[2] + extra_margin, cx + dx + b[2] + extra_margin)
            max_y = max(max_y, cy + b[3] + extra_margin, cy + dy + b[3] + extra_margin)

        box_x0, box_y0 = math.floor(min_x), math.floor(min_y)
        return box_x0, box_y0, max(1, math.ceil(max_x) - box_x0), max(1, math.ceil(max_y) - box_y0), line_boxes

    @staticmethod
    def _draw_patch(w: int, h: int, bx: int, by: int, lines: Sequence[str], font: Font, line_boxes: list, style: TextStyle) -> Image.Image:
        patch_text = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        draw_text = ImageDraw.Draw(patch_text)
        patch_shadow = Image.new("RGBA", (w, h), (0, 0, 0, 0)) if style.shadow else None

        for i, line in enumerate(lines):
            cx, cy, _ = line_boxes[i]
            local_xy = (cx - bx, cy - by)
            if style.shadow:
                s = style.shadow
                ImageDraw.Draw(patch_shadow).text((local_xy[0] + s.dx, local_xy[1] + s.dy), line, font=font,
                                                  fill=s.colour + (s.alpha,), anchor="mm",
                                                  stroke_width=s.spread, stroke_fill=s.colour + (s.alpha,))
            draw_text.text(local_xy, line, font=font, fill=style.fill + (style.alpha,), anchor="mm",
                           stroke_width=style.stroke_width,
                           stroke_fill=style.stroke + (style.alpha,) if style.stroke else None)

        if patch_shadow is not None:
            if style.shadow.blur > 0:
                patch_shadow = patch_shadow.filter(ImageFilter.GaussianBlur(style.shadow.blur))
            patch_shadow.alpha_composite(patch_text)
            return patch_shadow
        return patch_text

    @staticmethod
    def _blurred(layer: Image.Image, radius: float) -> Image.Image:
        """GaussianBlur on the box around drawn pixels plus reach margin (EPIC-014A)."""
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

    def ink_bounds(self, layer: Image.Image | ImagePatch) -> Rect | None:
        if isinstance(layer, ImagePatch):
            if layer.ink_bounds is not None:
                return layer.ink_bounds
            if layer.empty:
                return None
            box = layer.image.getchannel("A").point(lambda v: 255 if v > INK_ALPHA else 0).getbbox()
            px, py = layer.position
            return Rect(box[0] + px, box[1] + py, box[2] + px, box[3] + py) if box else None
        box = layer.getchannel("A").point(lambda v: 255 if v > INK_ALPHA else 0).getbbox()
        return Rect(*box) if box else None
