"""Small stateless drawing helpers shared by the effects."""
from __future__ import annotations

import math

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from vidkit.core import Colour, ImagePatch, VidkitError

__all__ = ["check_box", "check_positive", "draw_spaced", "draw_spaced_on_baseline", "ease", "fade", "measure_spaced", "panel", "tint", "wrap_text"]


def measure_spaced(text: str, font, tracking: float) -> float:
    """The width in pixels of `text` rendered with extra character tracking.

    >>> measure_spaced("", None, 0.1)
    0.0
    """
    if not text:
        return 0.0
    space = round(font.size * tracking) if tracking > 0 else 0
    return sum(font.getlength(c) + space for c in text) - space


def draw_spaced(d: ImageDraw.ImageDraw, xy: tuple[float, float], text: str, font, fill: tuple, tracking: float) -> None:
    """Draws `text` on `d` with extra character spacing for letter tracking; `xy` is the top left of the ink of the whole line.

    Every glyph rests on one baseline, found from the whole line, so a capital with a tall accent or a full stop is never drawn from the top of its own ink
    (the defect of the first trial frames, EPIC-013G).

    >>> from PIL import Image
    >>> im = Image.new("L", (80, 40)); draw_spaced(ImageDraw.Draw(im), (2, 2), "", ImageFont.load_default(), (255,), 0.1)
    """
    if not text:
        return
    draw_spaced_on_baseline(d, (xy[0], xy[1] - font.getbbox(text, anchor="ls")[1]), text, font, fill, tracking)


def draw_spaced_on_baseline(d: ImageDraw.ImageDraw, xy: tuple[float, float], text: str, font, fill: tuple, tracking: float) -> None:
    """Like `draw_spaced`, but `xy` is the left end of the baseline, so a line of capitals can be set level with another line of a different font.

    >>> from PIL import Image
    >>> im = Image.new("L", (80, 40)); draw_spaced_on_baseline(ImageDraw.Draw(im), (2, 30), "", ImageFont.load_default(), (255,), 0.1)
    """
    x, baseline = xy
    space = round(font.size * tracking) if tracking > 0 else 0
    for c in text:
        d.text((x, baseline), c, font=font, fill=fill, anchor="ls")
        x += font.getlength(c) + space


def wrap_text(text: str, font, max_width: float) -> list[str]:
    """Breaks `text` at spaces into lines no wider than `max_width` pixels (a single word wider than that stays whole on its own line).

    >>> wrap_text("", None, 100)
    []
    """
    lines: list[str] = []
    current = ""
    for word in text.split():
        trial = f"{current} {word}".strip()
        if current and font.getlength(trial) > max_width:
            lines.append(current)
            current = word
        else:
            current = trial
    if current:
        lines.append(current)
    return lines


def ease(u: float) -> float:
    """Smooth step on 0..1 (input clamped).

    >>> (ease(0.0), ease(0.5), ease(2.0))
    (0.0, 0.5, 1.0)
    """
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def fade(t: float, start: float, end: float, edge: float) -> float:
    """0 outside `[start, end]`, rising over `edge` seconds after `start` and falling over `edge` before `end`.

    >>> (fade(0.0, 1.0, 3.0, 0.5), fade(1.25, 1.0, 3.0, 0.5), fade(2.0, 1.0, 3.0, 0.5))
    (0.0, 0.5, 1.0)
    """
    if not start <= t <= end:
        return 0.0
    return min(ease((t - start) / edge), ease((end - t) / edge)) if edge > 0 else 1.0


def tint(size: tuple[int, int], colour: Colour, alpha: float) -> Image.Image:
    """A flat RGBA layer of one colour at `alpha` (0..1)."""
    return Image.new("RGBA", size, colour + (round(255 * max(0.0, min(1.0, alpha))),))


def panel(size: tuple[int, int], box: tuple[float, float, float, float], fill: Colour, outline: Colour, opacity: float, radius: float,
          line: float, glow: float = 0.0) -> ImagePatch:
    """A rounded translucent panel with an outline on a transparent layer; `glow` > 0 adds a soft halo blurred only around `box`."""
    w, h = size
    pad = (math.ceil(glow * 4) if glow > 0 else 2) + math.ceil(line) + 4
    px0, py0 = max(0, math.floor(box[0]) - pad), max(0, math.floor(box[1]) - pad)
    px1, py1 = min(w, math.ceil(box[2]) + pad), min(h, math.ceil(box[3]) + pad)
    if px1 <= px0 or py1 <= py0:
        return ImagePatch(Image.new("RGBA", (0, 0)), (0, 0), False, None, size)
    sub_box = (box[0] - px0, box[1] - py0, box[2] - px0, box[3] - py0)
    sub_size = (px1 - px0, py1 - py0)
    layer = Image.new("RGBA", sub_size, (0, 0, 0, 0))
    if glow > 0:
        halo = Image.new("RGBA", sub_size, (0, 0, 0, 0))
        ImageDraw.Draw(halo).rounded_rectangle(sub_box, radius=radius, outline=outline + (round(150 * opacity),), width=max(1, round(line * 2)))
        layer.alpha_composite(halo.filter(ImageFilter.GaussianBlur(glow)))
    draw = ImageDraw.Draw(layer)
    draw.rounded_rectangle(sub_box, radius=radius, fill=fill + (round(215 * opacity),), outline=outline + (round(255 * opacity),), width=max(1, round(line)))
    return ImagePatch(layer, (px0, py0), False, None, size)


def check_box(box: tuple[float, float, float, float], effect: str) -> None:
    """Raise a VidkitError unless `box` has a positive width and height.

    >>> check_box((0, 0, 10, 5), "FX-03")
    """
    if not (box[2] > box[0] and box[3] > box[1]):
        raise VidkitError(f"{effect}: the box {box} has no size", fix="give a box (x0, y0, x1, y1) with x1 > x0 and y1 > y0, in picture pixels")


def check_positive(value: float, name: str, effect: str) -> None:
    """Raise a VidkitError unless `value` is above 0.

    >>> check_positive(0.5, "grow", "FX-04")
    """
    if not value > 0:
        raise VidkitError(f"{effect}: {name} is {value}", fix=f"use a {name} above 0 seconds")


def warp_in(ctx, transform, image, size):
    """`image` warped by `transform` with the context's warper, or by the transform itself when the context has none (VK-155).

    >>> from vidkit.core import Affine, Ctx, Theme
    >>> warp_in(Ctx(Theme(), None, None, None), Affine.translate(1, 0), Image.new("RGBA", (2, 2), (9, 9, 9, 255)), (4, 2)).size
    (4, 2)
    """
    return ctx.warper.warp(transform, image, size) if ctx.warper is not None else transform.warp(image, size)

