"""Shared grain and vignette maths of FX-17 and the named light effects (VK-132); one copy, so the two cannot drift."""
from __future__ import annotations

import random

from PIL import Image, ImageChops

__all__ = ["TILE", "apply_grain", "grain_tile", "vignette_mask"]

TILE = 256   # side of the grain tile in pixels


def grain_tile(grain: float, seed: int) -> Image.Image:
    """A square of grey noise around mid grey, drawn from `seed` alone.

    >>> grain_tile(0.1, 1).size
    (256, 256)
    """
    rng, sigma = random.Random(seed), grain * 64.0
    return Image.frombytes("L", (TILE, TILE), bytes(min(255, max(0, round(rng.gauss(128, sigma)))) for _ in range(TILE * TILE)))


def apply_grain(image: Image.Image, tile: Image.Image, n: int) -> Image.Image:
    """Adds the tiled noise to an RGB `image`, shifted by frame number `n` so it moves from frame to frame.

    >>> apply_grain(Image.new("RGB", (8, 8), (100, 100, 100)), grain_tile(0.1, 1), 0).size
    (8, 8)
    """
    noise = Image.new("L", image.size, 128)
    ox, oy = (n * 97) % TILE, (n * 61) % TILE
    for y in range(-oy, image.size[1], TILE):
        for x in range(-ox, image.size[0], TILE):
            noise.paste(tile, (x, y))
    return ImageChops.add(image, Image.merge("RGB", (noise, noise, noise)), 1.0, -128)


def vignette_mask(size: tuple[int, int], amount: float) -> Image.Image:
    """The darkening mask of a vignette: 0 in the centre, up to `amount` of full black at the corners.

    >>> vignette_mask((16, 16), 0.5).getpixel((8, 8))
    0
    """
    ramp = Image.radial_gradient("L").resize(size, Image.BILINEAR)
    return ramp.point(lambda v: round(amount * max(0, v - 96) * 255 / 159))
