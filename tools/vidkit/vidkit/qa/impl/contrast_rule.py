"""VK-108: letters can be read against what is behind them."""
from __future__ import annotations

from collections import Counter
from collections.abc import Mapping

from PIL import Image, ImageChops, ImageFilter

from vidkit.core import Ctx, PillowCanvas
from vidkit.scene import Scene

from ..contracts.checks import LintRule
from ..models.finding import Finding
from .timeline import items

__all__ = ["ContrastRule", "contrast_ratio", "luminance"]

SOLID = 250           # alpha from which a pixel of the stroke is its own colour
BORDER_THICKNESS = 2.0  # a layer has a border when its solid pixels of another colour are at least this many reference pixels thick (scaled to the frame, D-191 3.3)
FAR = 64              # distance (sum of channel differences / 3) from the letter colour from which a solid pixel belongs to a border


def luminance(colour: tuple[int, int, int]) -> float:
    """Relative luminance of an sRGB colour, 0 to 1 (WCAG 2.x).

    >>> (luminance((0, 0, 0)), luminance((255, 255, 255)))
    (0.0, 1.0)
    """
    def lin(v: int) -> float:
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = colour[:3]
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast_ratio(a: float, b: float) -> float:
    """WCAG contrast ratio of two relative luminances, 1 to 21.

    >>> contrast_ratio(1.0, 0.0)
    21.0
    """
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


def _colours(image: Image.Image):
    """The `(r, g, b)` of every pixel of an RGB image, in order (read from the bytes, so it works on every Pillow).

    >>> list(_colours(Image.new("RGB", (2, 1), (1, 2, 3))))
    [(1, 2, 3), (1, 2, 3)]
    """
    data = image.tobytes()
    return zip(data[0::3], data[1::3], data[2::3])


def _far(a: tuple, b: tuple) -> bool:
    return sum(abs(x - y) for x, y in zip(a[:3], b[:3])) / 3 > FAR


class ContrastRule(LintRule):
    """For each layer that draws only letters (`glyph_only`), at one moment in the middle of the time it is shown (or the first moment it has ink), draws the layer alone on black and on white to get
    its strokes, takes the colour of the letters (the most common solid colour) and of a border (solid pixels far from it, when their average thickness around the letters is at least 2 reference pixels), and the background as the
    median luminance of the frame in a ring of `ring` reference pixels around the strokes (scaled to the frame; 6 of the reference frame). The text passes when its contrast ratio with the background is
    `minimum` or more, or when it has a border whose ratio with the letters is. A moment at which a motion (Remotion) layer is shown is skipped, because lint runs before motions are rendered. A warning.
    WCAG 4.5 for normal text is a place to start, not a law: it was written for web pages (SRC-531).

    >>> ContrastRule(None, 4.5).code
    'LINT-CONTRAST'
    """

    def __init__(self, ctx: Ctx, minimum: float, pointers: Mapping[int, str] | None = None, ring: float = 6.0, probes: int = 12) -> None:
        if minimum <= 0 or ring <= 0 or probes < 1:
            raise ValueError("minimum, ring and probes must be above 0")
        self._ctx, self._min, self._pointers, self._ring, self._probes = ctx, minimum, pointers or {}, ring, probes

    @property
    def code(self) -> str:
        return "LINT-CONTRAST"

    @staticmethod
    def _moves(layer) -> bool:
        return any(hasattr(clip, "still_only") for clip in layer.footage_clips())

    def _moment(self, item, total: float, size: tuple[int, int]) -> float | None:
        """The middle of the time the layer is shown, or the first of a few moments across it at which it has ink."""
        first, last = item.start, min(item.end, total)
        if last <= first:
            return None
        candidates = [(first + last) / 2] + [first + (last - first) * (k + 0.5) / self._probes for k in range(self._probes)]
        return next((t for t in candidates if item.layer.bounds(t - item.origin, self._ctx, size) is not None), None)

    def _strokes(self, layer, local: float, size: tuple[int, int], region: tuple[int, int, int, int]) -> tuple[Image.Image, Image.Image]:
        """`(alpha, colour)` of the layer inside `region`: drawn on black and on white, `alpha = 255 - (white - black)` and the colour is what it drew on black where alpha is full."""
        drawn = []
        for background in ((0, 0, 0), (255, 255, 255)):
            canvas = PillowCanvas(size, background)
            layer.draw(canvas, local, self._ctx)
            drawn.append(canvas.image.convert("RGB").crop(region))
        black, white = drawn
        return ImageChops.invert(ImageChops.subtract(white, black).split()[1]), black

    @staticmethod
    def _thickness(alpha: Image.Image, black: Image.Image, letters: tuple, other: int) -> float:
        """The average thickness, in pixels, of the solid pixels that are not the letter colour: their number over the length of the edge of the letters (the letter pixels that touch a pixel that is not one)."""
        data = bytes(255 if a >= SOLID and not _far(px, letters) else 0 for a, px in zip(alpha.tobytes(), _colours(black)))
        mask = Image.frombytes("L", alpha.size, data)
        edge = sum(1 for v in ImageChops.subtract(mask, mask.filter(ImageFilter.MinFilter(3))).tobytes() if v)
        return other / max(1, edge)

    def _verdict(self, scene: Scene, item, t: float, size: tuple[int, int]) -> float | None:
        """The best contrast ratio the layer reaches at `t` (against the background, or its border), or `None` when it has no solid strokes."""
        layer, local = item.layer, t - item.origin
        box = layer.bounds(local, self._ctx, size)
        ring = max(1, round(self._ring * size[0] / self._ctx.theme.reference_width))
        region = (max(0, int(box.x0) - ring - 2), max(0, int(box.y0) - ring - 2), min(size[0], int(box.x1) + ring + 3), min(size[1], int(box.y1) + ring + 3))
        alpha, black = self._strokes(layer, local, size, region)
        solid = [px for a, px in zip(alpha.tobytes(), _colours(black)) if a >= SOLID]
        if not solid:
            return None
        letters = Counter(solid).most_common(1)[0][0]
        other = [px for px in solid if _far(px, letters)]
        border = Counter(other).most_common(1)[0][0] if other and self._thickness(alpha, black, letters, len(other)) >= BORDER_THICKNESS * size[0] / self._ctx.theme.reference_width else None
        mask = alpha.point(lambda v: 255 if v > 8 else 0)
        around = ImageChops.subtract(mask.filter(ImageFilter.MaxFilter(2 * ring + 1)), mask)
        frame = scene.frame(t, self._ctx).convert("RGB").crop(region)
        lums = sorted(luminance(px) for m, px in zip(around.tobytes(), _colours(frame)) if m)
        if not lums:
            return None
        ratio = contrast_ratio(luminance(letters), lums[len(lums) // 2])
        return max(ratio, contrast_ratio(luminance(letters), luminance(border))) if border is not None else ratio

    def check(self, scene: Scene) -> list[Finding]:
        if self._ctx is None:
            return []
        total, size = scene.composition.frames / scene.composition.fps, scene.composition.size
        every = items(scene)
        moving = [i for i in every if self._moves(i.layer)]
        found, skipped = [], 0
        for item in (i for i in every if i.layer.glyph_only):
            t = self._moment(item, total, size)
            if t is None:
                continue
            if any(m.start <= t < m.end for m in moving):
                skipped += 1
                continue
            ratio = self._verdict(scene, item, t, size)
            if ratio is not None and ratio < self._min:
                found.append(Finding(self.code, f"{item.layer.text!r} has a contrast of {ratio:.1f}:1 against what is behind it (minimum {self._min:g}:1)", item.scene, t, severity="warning",
                                     pointer=self._pointers.get(id(item.layer)), fix="change the colour of the text, give it an outline or a panel, or move it over a calmer part of the picture"))
        if skipped and self._ctx.reporter is not None:
            self._ctx.reporter.info(f"LINT-CONTRAST: {skipped} text layer(s) skipped because a motion layer is shown with them (motions are rendered after lint)")
        return found
