"""Deterministic tiled cinematic particles for an opt-in foreground."""
from __future__ import annotations

import random
from PIL import Image, ImageChops, ImageDraw, ImageFilter


def particle_tile(kind: str, size: tuple[int, int], count: int, seed: int, radius: tuple[float, float], blur: float) -> Image.Image:
    """Draw periodic motifs, including copies crossing each tile edge."""
    w, h = size
    overlay = Image.new("RGBA", (w, h))
    draw = ImageDraw.Draw(overlay)
    rng = random.Random(seed)
    colours = {
        "red-glow": (255, 95, 50),
        "rain": (205, 225, 235),
        "mist": (215, 222, 228),
        "candle-bokeh": (255, 205, 130),
        "sun-dust": (255, 236, 198),
        "dust": (238, 220, 185),
        "warm-bokeh": (255, 182, 102),
    }
    colour = colours.get(kind, (255, 200, 120))
    for _ in range(count):
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        r = rng.uniform(*radius)
        alpha = rng.randint(48, 145)
        for dx in (-w, 0, w):
            for dy in (-h, 0, h):
                px, py = x + dx, y + dy
                if kind == "rain":
                    draw.line((px, py, px-r*0.4, py+r*3), fill=colour+(alpha,), width=max(1, round(r/4)))
                else:
                    draw.ellipse((px-r, py-r, px+r, py+r), fill=colour+(alpha,))
    if blur:
        # Blur on a padded 3x3 tile to keep the periodic boundary continuous.
        tiled = Image.new("RGBA", (3*w, 3*h))
        for x in range(3):
            for y in range(3):
                tiled.paste(overlay, (x*w, y*h))
        overlay = tiled.convert("RGBa").filter(ImageFilter.GaussianBlur(blur)).convert("RGBA").crop((w, h, 2*w, 2*h))
    return overlay


def repeat_particle_tile(tile: Image.Image) -> Image.Image:
    """Prepare the periodic premultiplied texture once per render size."""
    w, h = tile.size
    repeated = Image.new("RGBA", (3 * w, 3 * h))
    for x in range(3):
        for y in range(3):
            repeated.paste(tile, (x * w, y * h))
    return repeated.convert("RGBa")


def particle_frame(tile: Image.Image, t: float, speed: tuple[float, float], strength: float,
                   exclusions: tuple[tuple[float, float, float, float], ...],
                   size: tuple[int, int] | None = None) -> Image.Image:
    """Subpixel periodic screen layer with normalized protected rectangles."""
    w, h = size or tile.size
    tiled = tile if size is not None and tile.size == (3 * w, 3 * h) else repeat_particle_tile(tile)
    dx, dy = (t * speed[0]) % w, (t * speed[1]) % h
    ox = w - dx
    oy = h - dy
    if ox < 2:
        ox += w
    if oy < 2:
        oy += h
    frame = tiled.transform((w, h), Image.Transform.AFFINE,
        (1, 0, ox, 0, 1, oy), Image.Resampling.BICUBIC).convert("RGBA")
    alpha = frame.getchannel("A").point(lambda a: round(a * strength))
    if exclusions:
        cutout = Image.new("L", (w, h), 255)
        mask = ImageDraw.Draw(cutout)
        for left, top, right, bottom in exclusions:
            mask.rectangle((round(left*w), round(top*h), round(right*w), round(bottom*h)), fill=0)
        soft = cutout.filter(ImageFilter.GaussianBlur(max(1.0, min(w, h) * 0.015)))
        alpha = ImageChops.multiply(alpha, soft)
    rgb = Image.new("RGB", (w, h))
    rgb.paste(frame.convert("RGB"), (0, 0), alpha)
    return rgb


def practical_light(frame: Image.Image, threshold: int, radius: float, strength: float) -> Image.Image:
    """Screen a blurred selection of bright pixels over the source frame."""
    rgb = frame.convert("RGB")
    mask = rgb.convert("L").point(lambda value: 0 if value <= threshold else round((value-threshold)*255/(255-threshold)))
    glow = Image.new("RGB", rgb.size)
    glow.paste(rgb, (0, 0), mask)
    glow = glow.filter(ImageFilter.GaussianBlur(radius)).point(lambda value: round(value * strength))
    return ImageChops.screen(rgb, glow)
