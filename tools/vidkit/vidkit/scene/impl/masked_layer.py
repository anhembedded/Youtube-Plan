"""MaskedLayer decorator: masks and blends an inner Layer without file I/O (VK-115)."""
from __future__ import annotations

from PIL import Image, ImageDraw

from vidkit.core import Blender, Canvas, Ctx, Rect, Span

from ..contracts.layer import Layer
from ..models.layer_kind import LayerKind

__all__ = ["MaskedLayer"]


class MaskedLayer(Layer):
    """Applies a box mask or pre-loaded mask `Image` and `Blender` mode to `inner`.

    >>> MaskedLayer.kind.fget.__name__
    'kind'
    """

    def __init__(self, inner: Layer, blender: Blender, mode: str = "normal",
                 mask_box: tuple[int, int, int, int] | None = None,
                 feather: float = 0.0, mask_image: Image.Image | None = None,
                 missing_subject: str | None = None) -> None:
        self._inner, self._blender, self._mode = inner, blender, mode
        self._box, self._feather, self._mask_img = mask_box, feather, mask_image
        self.missing_subject = missing_subject

    @property
    def kind(self) -> LayerKind:
        return self._inner.kind

    @property
    def span(self) -> Span:
        return self._inner.span

    @property
    def source(self) -> str:
        return self._inner.source

    @property
    def text(self) -> str:
        return self._inner.text

    @property
    def moving(self) -> bool:
        return self._inner.moving

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        if self._box is not None:
            return Rect(*self._box)
        return self._inner.bounds(t, ctx, size)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        if ctx.canvas_factory is None:
            from ..models.errors import SceneError
            raise SceneError("MaskedLayer requires ctx.canvas_factory", fix="set ctx.canvas_factory")
        off = ctx.canvas_factory.create(canvas.size, (0, 0, 0))
        self._inner.draw(off, t, ctx)
        mask = self._mask_img
        if mask is None and self._box is not None:
            mask = Image.new("L", canvas.size, 0)
            ImageDraw.Draw(mask).rectangle(self._box, fill=255)
        out = self._blender.blend(canvas.image, off.image, self._mode, mask=mask, feather=self._feather)
        canvas.paste(out, (0, 0))
