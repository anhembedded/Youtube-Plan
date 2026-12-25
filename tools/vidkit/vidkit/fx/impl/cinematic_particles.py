"""Deterministic tiled cinematic particles and quarter-res practical light."""
from __future__ import annotations

import random
from PIL import Image, ImageChops, ImageDraw, ImageFilter


def default_particle_options(kind: str) -> dict:
    """Calibrated default particle parameters (function avoids module-level dict state)."""
    table = (
        ("warm-bokeh", (18, (18.0, 48.0), 10.0, (4.0, 2.0), 0.70, 906)),
        ("candle-bokeh", (16, (16.0, 42.0), 9.0, (3.0, 1.5), 0.72, 907)),
        ("dust", (56, (1.5, 3.0), 1.4, (4.0, 2.0), 0.65, 908)),
        ("sun-dust", (64, (1.5, 3.4), 1.6, (5.0, 2.5), 0.72, 909)),
        ("rain", (105, (6.0, 14.0), 0.9, (18.0, 42.0), 0.78, 910)),
        ("mist", (12, (48.0, 96.0), 22.0, (3.0, 0.8), 0.45, 911)),
        ("red-glow", (14, (28.0, 64.0), 14.0, (2.0, 1.0), 0.62, 912)),
    )
    count, radius, blur, speed, strength, seed = dict(table).get(kind, (24, (8.0, 20.0), 4.0, (4.0, 2.0), 0.60, 913))
    return {"count": count, "radius": radius, "blur": blur, "speed": speed,
            "strength": strength, "seed": seed, "exclusions": ()}


def particle_tile(kind: str, size: tuple[int, int], count: int, seed: int, radius: tuple[float, float], blur: float) -> Image.Image:
    """Draw periodic motifs, including copies crossing each tile edge."""
    w, h = size
    overlay = Image.new("RGBA", (w, h))
    draw = ImageDraw.Draw(overlay)
    rng = random.Random(seed)
    colours = (
        ("red-glow", (255, 95, 50)), ("rain", (205, 225, 235)), ("mist", (215, 222, 228)),
        ("candle-bokeh", (255, 205, 130)), ("sun-dust", (255, 236, 198)),
        ("dust", (238, 220, 185)), ("warm-bokeh", (255, 182, 102)),
    )
    colour = dict(colours).get(kind, (255, 200, 120))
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
    """Subpixel periodic screen layer with softly feathered protected rectangles."""
    w, h = size or tile.size
    tiled = tile if size is not None and tile.size == (3 * w, 3 * h) else repeat_particle_tile(tile)
    dx, dy = (t * speed[0]) % w, (t * speed[1]) % h
    ox, oy = w - dx, h - dy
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
        alpha = ImageChops.multiply(alpha, cutout.filter(ImageFilter.GaussianBlur(max(1.0, min(w, h) * 0.015))))
    rgb = Image.new("RGB", (w, h))
    rgb.paste(frame.convert("RGB"), (0, 0), alpha)
    return rgb


def legacy_foreground_sprite(kind: str, w: int, h: int) -> Image.Image:
    """Opt-in legacy sprite path kept only for VP-906 regression comparisons."""
    scale = max(0.5, w / 854.0)
    pad_x, pad_y = round(120 * scale), round(64 * scale)
    ov = Image.new("RGBA", (w + pad_x, h + pad_y), (0, 0, 0, 0))
    draw = ImageDraw.Draw(ov)
    rng = random.Random(906 + sum(ord(c) for c in kind))
    if kind in ("warm-bokeh", "candle-bokeh"):
        colour = (255, 176, 92) if kind == "warm-bokeh" else (255, 205, 130)
        for _ in range(18):
            x, y, r = rng.uniform(0, ov.width), rng.uniform(0, ov.height), rng.uniform(18, 58) * scale
            draw.ellipse((x - r, y - r, x + r, y + r), fill=colour + (rng.randint(7, 20),))
        ov = ov.filter(ImageFilter.GaussianBlur(14 * scale))
    elif kind in ("dust", "sun-dust"):
        for _ in range(64):
            x, y, r = rng.uniform(0, ov.width), rng.uniform(0, ov.height), rng.uniform(0.7, 2.0) * scale
            a = rng.randint(10, 30) if kind == "sun-dust" else rng.randint(7, 20)
            draw.ellipse((x - r, y - r, x + r, y + r), fill=(255, 232, 190, a))
        ov = ov.filter(ImageFilter.GaussianBlur(1.4 * scale))
    elif kind == "rain":
        for _ in range(110):
            x, y, length = rng.uniform(0, ov.width), rng.uniform(0, ov.height), rng.uniform(14, 32) * scale
            draw.line((x, y, x - length * 0.22, y + length),
                      fill=(205, 225, 235, rng.randint(18, 42)), width=max(1, round(scale)))
        ov = ov.filter(ImageFilter.GaussianBlur(0.7 * scale))
    raw = ov.convert("RGBA")
    rgb = Image.new("RGB", raw.size, (0, 0, 0))
    rgb.paste(raw.convert("RGB"), (0, 0), raw.getchannel("A").point(lambda a: round(a * 0.55)))
    return rgb


def practical_light(frame: Image.Image, threshold: int, radius: float, strength: float) -> Image.Image:
    """Screen a blurred highlight bloom (1/4 resolution on full frames, EPIC-055D)."""
    rgb = frame.convert("RGB")
    w, h = rgb.size
    divisor = 4 if min(w, h) >= 240 else 1
    small = (max(1, w // divisor), max(1, h // divisor))
    src = rgb.resize(small, Image.Resampling.BILINEAR) if divisor > 1 else rgb
    mask = src.convert("L").point(lambda value: 0 if value <= threshold else round((value-threshold)*255/(255-threshold)))
    glow = Image.new("RGB", small)
    glow.paste(src, (0, 0), mask)
    glow = glow.filter(ImageFilter.GaussianBlur(max(0.5, radius / divisor)))
    if divisor > 1:
        glow = glow.resize((w, h), Image.Resampling.BILINEAR)
    return ImageChops.screen(rgb, glow.point(lambda value: round(value * strength)))
