"""Diagonal split panel layout for `vidkit.comic` (VK-156)."""
from __future__ import annotations

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Ctx, Picture, Rect, Span
from vidkit.scene import LayerKind

from ..contracts import PanelFrameLayout
from ..models import ComicError

__all__ = ["DiagonalSplitLayer"]


class DiagonalSplitLayer(PanelFrameLayout):
    """Splits frame diagonally between `left_picture` and `right_picture` with a crisp comic gutter.

    >>> from PIL import Image
    >>> from vidkit.core import Picture, Span
    >>> p = Picture(Image.new("RGBA", (8, 8)), (0, 0, 0))
    >>> DiagonalSplitLayer(p, p, 0.6, 0.4, Span(0.0, 1.0)).panel_polygon(0.5, (100, 100))[0]
    (60.0, 0.0)
    """

    def __init__(
        self,
        left_picture: Picture,
        right_picture: Picture,
        split_top_x: float,
        split_bottom_x: float,
        span: Span,
        gutter_width_ratio: float = 0.008,
        gutter_colour: tuple[int, int, int] = (255, 255, 255),
        source: str = "MasterFrame",
    ) -> None:
        if not (0.0 <= split_top_x <= 1.0 and 0.0 <= split_bottom_x <= 1.0):
            raise ComicError("split_top_x and split_bottom_x must be in [0.0, 1.0]", fix="use normalized x ratios")
        self._left = left_picture
        self._right = right_picture
        self._top_x = split_top_x
        self._bot_x = split_bottom_x
        self._span = span
        self._gutter_ratio = gutter_width_ratio
        self._gutter_colour = gutter_colour
        self._source = source

    @property
    def kind(self) -> LayerKind:
        return LayerKind.IMAGE if self._source else LayerKind.OVERLAY

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source(self) -> str:
        return self._source

    @property
    def text(self) -> str:
        return ""

    def panel_polygon(self, t: float, size: tuple[int, int]) -> tuple[tuple[float, float], ...]:
        w, h = size
        return ((self._top_x * w, 0.0), (float(w), 0.0), (float(w), float(h)), (self._bot_x * w, float(h)))

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        return Rect(0.0, 0.0, float(size[0]), float(size[1])) if self.active(t) else None

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        if not self.active(t):
            return
        w, h = canvas.size
        left_img = self._left.image.convert("RGBA").resize((w, h), Image.Resampling.LANCZOS)
        right_img = self._right.image.convert("RGBA").resize((w, h), Image.Resampling.LANCZOS)
        mask = Image.new("L", (w, h), 0)
        poly = self.panel_polygon(t, (w, h))
        ImageDraw.Draw(mask).polygon(poly, fill=255)
        out = left_img.copy()
        out.paste(right_img, (0, 0), mask)
        gw = max(1, round(self._gutter_ratio * min(w, h)))
        ImageDraw.Draw(out).line([(self._top_x * w, 0), (self._bot_x * w, h)], fill=(*self._gutter_colour, 255), width=gw)
        canvas.composite(out)
