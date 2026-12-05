"""Diagonal split panel layout for `vidkit.comic` (VK-156, VK-170)."""
from __future__ import annotations

from PIL import Image, ImageDraw

from vidkit.core import Canvas, Ctx, Picture, Rect, Span
from vidkit.scene import LayerKind

from ..contracts import PanelFrameLayout
from ..models import ComicError, SplitKeyframe

__all__ = ["DiagonalSplitLayer"]


def _ease(u: float, kind: str) -> float:
    u = max(0.0, min(1.0, u))
    if kind == "linear":
        return u
    if kind == "ease_in":
        return u * u
    if kind == "ease_out":
        return 1.0 - (1.0 - u) * (1.0 - u)
    return 3.0 * u * u - 2.0 * u * u * u


class DiagonalSplitLayer(PanelFrameLayout):
    """Splits frame diagonally between `left_picture` and `right_picture` with optional animated `split_keys`.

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
        split_top_x: float = 0.5,
        split_bottom_x: float = 0.5,
        span: Span = Span(0.0, 1.0),
        gutter_width_ratio: float = 0.008,
        gutter_colour: tuple[int, int, int] = (255, 255, 255),
        source: str = "MasterFrame",
        split_keys: tuple[SplitKeyframe, ...] = (),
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
        self._split_keys = tuple(sorted(split_keys, key=lambda k: k.at))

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

    def _split_at(self, t: float) -> tuple[float, float]:
        if not self._split_keys:
            return (self._top_x, self._bot_x)
        t_rel = t - self._span.start
        if t_rel <= self._split_keys[0].at:
            k0 = self._split_keys[0]
            return (k0.split_top_x, k0.split_bottom_x)
        for k0, k1 in zip(self._split_keys, self._split_keys[1:]):
            if t_rel <= k1.at:
                u = _ease((t_rel - k0.at) / max(1e-6, k1.at - k0.at), k1.easing)
                return (
                    max(0.0, min(1.0, k0.split_top_x + (k1.split_top_x - k0.split_top_x) * u)),
                    max(0.0, min(1.0, k0.split_bottom_x + (k1.split_bottom_x - k0.split_bottom_x) * u)),
                )
        kl = self._split_keys[-1]
        return (kl.split_top_x, kl.split_bottom_x)

    def panel_polygon(self, t: float, size: tuple[int, int]) -> tuple[tuple[float, float], ...]:
        w, h = size
        top_x, bot_x = self._split_at(t)
        return ((top_x * w, 0.0), (float(w), 0.0), (float(w), float(h)), (bot_x * w, float(h)))

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        return Rect(0.0, 0.0, float(size[0]), float(size[1])) if self.active(t) else None

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        if not self.active(t):
            return
        w, h = canvas.size
        top_x, bot_x = self._split_at(t)
        if top_x >= 1.0 - 1e-6 and bot_x >= 1.0 - 1e-6:
            canvas.composite(self._left.image.convert("RGBA").resize((w, h), Image.Resampling.LANCZOS))
            return
        if top_x <= 1e-6 and bot_x <= 1e-6:
            canvas.composite(self._right.image.convert("RGBA").resize((w, h), Image.Resampling.LANCZOS))
            return
        left_img = self._left.image.convert("RGBA").resize((w, h), Image.Resampling.LANCZOS)
        right_img = self._right.image.convert("RGBA").resize((w, h), Image.Resampling.LANCZOS)
        mask = Image.new("L", (w, h), 0)
        ImageDraw.Draw(mask).polygon(self.panel_polygon(t, (w, h)), fill=255)
        out = left_img.copy()
        out.paste(right_img, (0, 0), mask)
        gw = max(1, round(self._gutter_ratio * min(w, h)))
        ImageDraw.Draw(out).line([(top_x * w, 0), (bot_x * w, h)], fill=(*self._gutter_colour, 255), width=gw)
        canvas.composite(out)
