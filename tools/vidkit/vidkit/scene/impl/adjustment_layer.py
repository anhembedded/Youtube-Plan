"""AdjustmentLayer: grades or blurs everything drawn below it (VK-129, D-199 section 3.2)."""
from __future__ import annotations

from PIL import Image, ImageEnhance, ImageFilter

from vidkit.core import Canvas, Ctx, Span

from ..contracts.layer import Layer
from .alpha_filter import join_alpha, split_alpha
from ..models.adjust_spec import AdjustSpec
from ..models.layer_kind import LayerKind

__all__ = ["AdjustmentLayer"]


class AdjustmentLayer(Layer):
    """Reads the canvas as drawn so far, changes it as `spec` says, and writes it back; layers drawn above it are untouched.

    >>> AdjustmentLayer(Span(0.0, 1.0), AdjustSpec(brightness=0.5)).detail
    'adjust brightness=0.5'
    """

    def __init__(self, span: Span, spec: AdjustSpec) -> None:
        self._span, self._spec = span, spec

    @property
    def kind(self) -> LayerKind:
        return LayerKind.OVERLAY

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source(self) -> str:
        return ""

    @property
    def text(self) -> str:
        return ""

    @property
    def detail(self) -> str:
        """The parameters in one line, for `--info` (VK-129)."""
        return self._spec.describe()

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        s = self._spec
        if s.is_identity:
            return
        below, alpha = split_alpha(canvas.image)
        out = below
        if s.brightness != 1.0:
            out = ImageEnhance.Brightness(out).enhance(s.brightness)
        if s.contrast != 1.0:
            out = ImageEnhance.Contrast(out).enhance(s.contrast)
        if s.saturation != 1.0:
            out = ImageEnhance.Color(out).enhance(s.saturation)
        if s.blur > 0.0 and alpha is None:
            out = out.filter(ImageFilter.GaussianBlur(s.blur))
        if s.tint_amount > 0.0:
            out = Image.blend(out, Image.new("RGB", out.size, s.tint), min(1.0, s.tint_amount))
        if s.strength < 1.0:
            out = Image.blend(below, out, max(0.0, s.strength))
        result = join_alpha(out, alpha)
        if s.blur > 0.0 and alpha is not None:       # blur the colour weighted by its alpha, so a soft edge keeps its colour (no dark fringe)
            result = result.convert("RGBa").filter(ImageFilter.GaussianBlur(s.blur)).convert("RGBA")
        canvas.replace(result)
