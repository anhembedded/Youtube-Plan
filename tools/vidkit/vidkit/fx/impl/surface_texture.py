"""Shared grain and vignette maths of FX-17 and the named light effects (VK-132); one copy, so the two cannot drift."""
from __future__ import annotations

import random

from PIL import Image, ImageChops

from vidkit.core import VidkitError

__all__ = ["TILE", "apply_grain", "grain_tile", "real_numbers", "real_vignette_keep", "vignette_mask"]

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


def real_numbers(what: str):
    """The numpy module, or an error that names the fix when it is not installed (D-116).

    >>> real_numbers("test").__name__
    'numpy'
    """
    try:
        import numpy
    except ImportError as e:
        raise VidkitError(f"{what} needs numpy, which is not installed", fix="run `pip install numpy` (or `pip install vidkit[motion]`), or leave `precision` out") from e
    return numpy


def real_vignette_keep(np, size: tuple[int, int], amount: float):
    """How much of each pixel a vignette keeps, as float32 `(h, w, 1)` from 1 in the centre down to `1 - amount` at the corners: the maths of `vignette_mask` without its 8-bit steps.

    >>> import numpy
    >>> float(real_vignette_keep(numpy, (8, 8), 0.5)[4, 4, 0])
    1.0
    """
    w, h = size
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.minimum(1.0, np.sqrt(((xx + 0.5 - w / 2.0) / (w / 2.0)) ** 2 + ((yy + 0.5 - h / 2.0) / (h / 2.0)) ** 2) / 2.0 ** 0.5)     # Pillow's radial gradient is 255 at the corners
    return (1.0 - amount * np.maximum(0.0, 255.0 * r - 96.0) / 159.0)[..., None].astype(np.float32)
