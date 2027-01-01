"""Pure stateless helpers for literary cinema typography (PRO-026)."""
from __future__ import annotations

import math

from PIL import Image, ImageDraw, ImageFilter

from vidkit.core import Canvas, Colour, ImagePatch

from .drawing import draw_spaced_on_baseline, measure_spaced

__all__ = ["corner_scrim_patch", "draw_hairline", "place_patch", "render_tracked_text", "tracked_text_pad"]


def tracked_text_pad(soft_shadow: float, shadow_offset: tuple[int, int] = (0, 2)) -> int:
    """Compute pixel padding around a tracked line so soft shadow blur never clips.

    >>> tracked_text_pad(0.0, (0, 2))
    4
    """
    return max(4, math.ceil(soft_shadow * 3) + max(abs(shadow_offset[0]), abs(shadow_offset[1])) + 2)


def _draw_soft_shadow(
    w: int,
    h: int,
    pos: tuple[float, float],
    text: str,
    font,
    tracking: float,
    soft_shadow: float,
    shadow_alpha: float,
    alpha: float,
) -> Image.Image:
    sh = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw_spaced_on_baseline(ImageDraw.Draw(sh), pos, text, font, (6, 5, 4, round(255 * shadow_alpha * alpha)), tracking)
    return sh.filter(ImageFilter.GaussianBlur(soft_shadow))


def render_tracked_text(
    text: str,
    font,
    tracking: float,
    colour: Colour,
    alpha: float = 1.0,
    soft_shadow: float = 0.0,
    shadow_alpha: float = 0.55,
    shadow_offset: tuple[int, int] = (0, 2),
) -> Image.Image:
    """Render one tracked line on a transparent RGBA patch with optional soft feathered shadow.

    >>> from PIL import ImageFont
    >>> render_tracked_text("", ImageFont.load_default(), 0.1, (240, 236, 226)).size
    (1, 1)
    """
    if not text:
        return Image.new("RGBA", (1, 1), (0, 0, 0, 0))
    pad = tracked_text_pad(soft_shadow, shadow_offset)
    bbox = font.getbbox(text, anchor="ls")
    ascent, descent = max(1, -bbox[1]), max(1, bbox[3])
    w, h = max(1, math.ceil(measure_spaced(text, font, tracking))) + pad * 2, ascent + descent + pad * 2
    baseline = pad + ascent
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    if soft_shadow > 0 and alpha > 0:
        layer.alpha_composite(_draw_soft_shadow(w, h, (pad + shadow_offset[0], baseline + shadow_offset[1]), text, font, tracking, soft_shadow, shadow_alpha, alpha))
    draw_spaced_on_baseline(ImageDraw.Draw(layer), (pad, baseline), text, font, (*colour, round(255 * alpha)), tracking)
    return layer


def place_patch(
    canvas: Canvas | Image.Image,
    patch: Image.Image,
    xy: tuple[float, float],
    anchor: str = "mm",
    alpha: float = 1.0,
) -> None:
    """Composite `patch` onto a `Canvas` or RGBA `Image` aligned by `anchor` at `xy`.

    >>> im = Image.new("RGBA", (20, 20), (0, 0, 0, 0))
    >>> place_patch(im, Image.new("RGBA", (4, 4), (255, 255, 255, 255)), (10, 10), "mm", 1.0)
    >>> im.getpixel((10, 10))[3]
    255
    """
    if alpha <= 0 or patch.width == 0 or patch.height == 0:
        return
    x, y = xy
    pw, ph = patch.size
    if "r" in anchor:
        x -= pw
    elif "m" in anchor[0]:
        x -= pw / 2
    if "b" in anchor:
        y -= ph
    elif len(anchor) > 1 and anchor[1] == "m":
        y -= ph / 2
    pos = (round(x), round(y))
    if isinstance(canvas, Image.Image):
        src = patch
        if alpha < 1.0:
            a = src.getchannel("A").point(lambda v: round(v * alpha))
            src = src.copy()
            src.putalpha(a)
        canvas.alpha_composite(src, pos)
    else:
        canvas.composite(ImagePatch(patch, pos), alpha)


def draw_hairline(
    canvas: Canvas | Image.Image,
    x0: float,
    y: float,
    width: float,
    thickness: float,
    colour: Colour,
    alpha: float,
) -> None:
    """Draw a clean anti-aliased horizontal hairline with no dark border.

    >>> im = Image.new("RGBA", (20, 10), (0, 0, 0, 0))
    >>> draw_hairline(im, 2, 5, 16, 1, (197, 160, 89), 0.55)
    >>> im.getpixel((10, 5))[3] > 0
    True
    """
    rw = max(1, round(width))
    rh = max(1, round(thickness))
    a_val = max(0, min(255, round(255 * alpha)))
    if a_val <= 0:
        return
    rule = Image.new("RGBA", (rw, rh), (*colour, a_val))
    pos = (round(x0), round(y))
    if isinstance(canvas, Image.Image):
        canvas.alpha_composite(rule, pos)
    else:
        canvas.composite(ImagePatch(rule, pos))


def corner_scrim_patch(
    size: tuple[int, int],
    center: tuple[float, float] = (0.08, 0.90),
    radii: tuple[float, float] = (0.58, 0.58),
    strength: float = 0.68,
    colour: Colour = (8, 6, 4),
    power: float = 2.2,
) -> Image.Image:
    """Create a smooth, banding-free elliptical radial scrim anchored at a corner (PRO-026).

    >>> p = corner_scrim_patch((64, 36), strength=0.7)
    >>> (p.size, p.getpixel((0, 35))[3] > p.getpixel((63, 0))[3])
    ((64, 36), True)
    """
    w, h = size
    cx, cy = w * center[0], h * center[1]
    rx, ry = max(1.0, w * radii[0]), max(1.0, h * radii[1])
    try:
        import numpy as np
    except ImportError:
        return _corner_scrim_pillow(size, cx, cy, rx, ry, strength, colour, power)
    yy, xx = np.ogrid[:h, :w]
    dist = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
    alpha = (np.clip(1.0 - dist, 0.0, 1.0) ** power * 255.0 * max(0.0, min(1.0, strength))).astype(np.uint8)
    patch = Image.new("RGBA", (w, h), (*colour, 0))
    patch.putalpha(Image.fromarray(alpha, "L"))
    return patch


def _corner_scrim_pillow(
    size: tuple[int, int],
    cx: float,
    cy: float,
    rx: float,
    ry: float,
    strength: float,
    colour: Colour,
    power: float,
) -> Image.Image:
    w, h = size
    g = Image.radial_gradient("L")
    edge = max(1, g.getpixel((128, 0)))
    g = g.resize((max(1, round(2 * rx)), max(1, round(2 * ry))), Image.BILINEAR)
    field = Image.new("L", (w, h), 255)
    field.paste(g, (round(cx - rx), round(cy - ry)))
    clamped = max(0.0, min(1.0, strength))
    lut = [round(max(0.0, min(1.0, 1.0 - v / edge)) ** power * 255.0 * clamped) for v in range(256)]
    patch = Image.new("RGBA", (w, h), (*colour, 0))
    patch.putalpha(field.point(lut))
    return patch
