"""The tactical-glass finish of MapPlate: a soft bronze bloom, a bevelled bronze edge and a gentle tilt (VK-72, EPIC-018H). Drawn on a label-free base map only."""
from __future__ import annotations

from PIL import Image, ImageChops, ImageDraw, ImageFilter

from ..contracts.map_style import MapStyle
from .map_view import perspective_coeffs, tilt_quad

__all__ = ["finish_glass"]


def _bloom(layer: Image.Image, colour: tuple[int, int, int], k: float) -> Image.Image:
    """Light spilled by the bright lines: the bright part of the layer, blurred, in the bloom colour, added over it."""
    bright = layer.convert("L").point(lambda v: min(255, max(0, (v - 90) * 3)))
    bright = ImageChops.multiply(bright, layer.getchannel("A"))
    halo = bright.filter(ImageFilter.GaussianBlur(max(2, round(7 * k)))).point(lambda v: round(v * 0.55))
    out = Image.new("RGBA", layer.size, colour + (0,))
    out.putalpha(halo)
    return Image.alpha_composite(layer, out)


def _bevel(layer: Image.Image, slab: tuple[float, float, float, float], colour: tuple[int, int, int], k: float) -> None:
    """A machined edge round the slab: light on the top and left, dark on the bottom and right."""
    x0, y0, x1, y1 = (round(v) for v in slab)
    w, d = max(2, round(3 * k)), ImageDraw.Draw(layer)
    dark = tuple(round(c * 0.45) for c in colour)
    for i in range(w):
        d.line((x0 + i, y0 + i, x1 - 1 - i, y0 + i), fill=colour + (235,))
        d.line((x0 + i, y0 + i, x0 + i, y1 - 1 - i), fill=colour + (235,))
        d.line((x0 + i, y1 - 1 - i, x1 - 1 - i, y1 - 1 - i), fill=dark + (235,))
        d.line((x1 - 1 - i, y0 + i, x1 - 1 - i, y1 - 1 - i), fill=dark + (235,))


def _tilt(layer: Image.Image, degrees: float) -> Image.Image:
    w, h = layer.size
    coeffs = perspective_coeffs(tilt_quad((w, h), degrees), [(0.0, 0.0), (float(w), 0.0), (float(w), float(h)), (0.0, float(h))])
    return layer.transform((w, h), Image.Transform.PERSPECTIVE, coeffs, Image.Resampling.BILINEAR)


def finish_glass(layer: Image.Image, style: MapStyle, slab: tuple[float, float, float, float], k: float, tilt: bool = True) -> Image.Image:
    """The layer with the style's bloom, bevel and tilt applied, in that order; a style with none of them (and a layer with `tilt=False`) comes back unchanged.

    >>> finish_glass(Image.new("RGBA", (4, 4)), type("S", (), {"bloom": lambda s: None, "bevel": lambda s: None, "tilt_degrees": lambda s: 0.0})(), (0, 0, 4, 4), 1.0).size
    (4, 4)
    """
    bloom, bevel, degrees = style.bloom(), style.bevel(), style.tilt_degrees()
    if bevel is not None:
        _bevel(layer, slab, bevel, k)
    if bloom is not None:
        layer = _bloom(layer, bloom, k)
    return _tilt(layer, degrees) if tilt and degrees > 0 else layer
