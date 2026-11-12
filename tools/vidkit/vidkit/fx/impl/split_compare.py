"""FX-06: two pictures one above the other, each focused on its own detail."""
from __future__ import annotations

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Crop, Ctx, ImageSampler, Picture

from ..contracts.overlay import Overlay
from .drawing import check_box, check_positive, ease

__all__ = ["SplitCompare"]


class SplitCompare(Overlay):
    """The top half shows `focus_a` of `picture_a`, the bottom half `focus_b` of `picture_b` (boxes in picture pixels); each half shows its box with `margin` times its size around it (so the detail is not cut), slides in from its own
    side over `slide` seconds and pushes in slowly. It paints the whole frame, so it is the bottom layer; the source line names both pictures.

    >>> SplitCompare(None, None, (0, 0, 10, 10), (0, 0, 10, 10), None, "A | B", (0.0, 2.0)).fx_id
    'FX-06'
    """
    fx_id, title = "FX-06", "Split compare"
    kind, text = "image", ""

    def __init__(self, picture_a: Picture, picture_b: Picture, focus_a: tuple[float, float, float, float], focus_b: tuple[float, float, float, float],
                 sampler: ImageSampler, source: str, span: tuple[float, float], slide: float = 0.6, push: float = 0.05, margin: float = 1.7) -> None:
        check_box(focus_a, "FX-06")
        check_box(focus_b, "FX-06")
        check_positive(slide, "slide", "FX-06")
        self._pa, self._pb, self._fa, self._fb, self._sampler = picture_a, picture_b, focus_a, focus_b, sampler
        self._source, self._span, self._slide, self._push, self._margin = source, span, slide, push, margin

    @property
    def moving(self) -> bool:
        return True

    @property
    def span(self) -> tuple[float, float]:
        return self._span

    @property
    def source(self) -> str:
        return self._source

    def amount(self, t: float) -> float:
        return 1.0 if self._span[0] <= t < self._span[1] else 0.0

    def _half(self, picture: Picture, focus, size: tuple[int, int], t: float) -> Image.Image:
        x0, y0, x1, y1 = focus
        width = max(x1 - x0, (y1 - y0) * size[0] / size[1]) * self._margin / (1 + self._push * (t - self._span[0]))
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        return self._sampler.sample(picture, Crop(cx - width / 2, cy - width * size[1] / size[0] / 2, width), size)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        w, h = canvas.size
        half = h // 2
        move = 1 - ease((t - self._span[0]) / self._slide)
        canvas.fill(ctx.theme.background)
        canvas.paste(self._half(self._pa, self._fa, (w, half), t), (round(-w * move), 0))
        canvas.paste(self._half(self._pb, self._fb, (w, h - half), t), (round(w * move), half))
        line = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(line).rectangle((0, half - max(1, round(3 * w / ctx.theme.reference_width)), w, half + max(1, round(3 * w / ctx.theme.reference_width))), fill=ctx.theme.accent + (255,))
        canvas.composite(line)
