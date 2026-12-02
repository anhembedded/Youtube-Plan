"""The five named light and texture effects of `fx: effect` (VK-132); grain and vignette reuse the FX-17 maths."""
from __future__ import annotations

from PIL import Image, ImageChops, ImageFilter

from ..contracts.light_effect import LightEffect
from .surface_texture import apply_grain, grain_tile, real_numbers, real_vignette_keep, vignette_mask

__all__ = ["ChromaticOffset", "FilmGrain", "Glow", "LightSweep", "Vignette"]

FPS_FOR_NOISE = 30   # grain moves once per 1/30 s, whatever the project frame rate


class Glow(LightEffect):
    """Bright parts bloom: blur the highlights at half resolution and add them back.

    >>> Glow(8.0, 0.5, 170).describe()
    'glow radius=8 strength=0.5 threshold=170'
    """

    def __init__(self, radius: float, strength: float, threshold: float) -> None:
        self._radius, self._strength, self._threshold = radius, strength, threshold

    grows = True   # the light it adds past the shape raises the alpha, so a glow on a clear sheet shows

    def apply(self, image: Image.Image, t: float, local: float) -> Image.Image:
        small = image.reduce(4)   # a sixteenth of the pixels: the blur is soft anyway
        lut = [round(v * self._strength) if v >= self._threshold else 0 for v in range(256)] * 3
        lit = small.point(lut).filter(ImageFilter.GaussianBlur(max(0.5, self._radius / 4.0)))
        return ImageChops.add(image, lit.resize(image.size, Image.BILINEAR))

    def describe(self) -> str:
        return f"glow radius={self._radius:g} strength={self._strength:g} threshold={self._threshold:g}"


class FilmGrain(LightEffect):
    """Moving fine noise from a seeded tile (the same tile maths as FX-17).

    >>> FilmGrain(0.08, 3).describe()
    'film-grain amount=0.08 seed=3'
    """

    def __init__(self, amount: float, seed: int) -> None:
        self._amount, self._seed, self._tile = amount, seed, grain_tile(amount, seed)

    def apply(self, image: Image.Image, t: float, local: float) -> Image.Image:
        return apply_grain(image, self._tile, int(t * FPS_FOR_NOISE))

    def describe(self) -> str:
        return f"film-grain amount={self._amount:g} seed={self._seed}"


class Vignette(LightEffect):
    """Darkens the corners (the same mask maths as FX-17). With `precision` 1 the mask and the darkening are worked out as real numbers and rounded once at the end (needs
    numpy); that alone gives the same grey levels and the same steps as the 8-bit mask (measured in EPIC-036L), so it is the base for `dither`, which adds that many levels of
    seeded noise before the rounding and breaks the steps up (a dither above 0 implies `precision` 1). Both are off by default.

    >>> Vignette(0.4).describe()
    'vignette amount=0.4'
    """

    def __init__(self, amount: float, precision: float = 0.0, dither: float = 0.0, seed: int = 0) -> None:
        self._amount, self._precise, self._dither, self._seed = amount, precision >= 0.5 or dither > 0.0, dither, seed
        self._cached: tuple[tuple[int, int], Image.Image, Image.Image] | None = None   # (size, mask, black) of the last frame size
        self._real: tuple[tuple[int, int], object] | None = None                       # (size, float mask) of the last frame size

    def apply(self, image: Image.Image, t: float, local: float) -> Image.Image:
        if self._precise:
            return self._apply_real(image, t)
        if self._cached is None or self._cached[0] != image.size:
            self._cached = (image.size, vignette_mask(image.size, self._amount), Image.new("RGB", image.size, (0, 0, 0)))
        return Image.composite(self._cached[2], image, self._cached[1])

    def _apply_real(self, image: Image.Image, t: float) -> Image.Image:
        np = real_numbers("the vignette `precision`")
        if self._real is None or self._real[0] != image.size:
            self._real = (image.size, real_vignette_keep(np, image.size, self._amount))
        out = np.asarray(image.convert("RGB"), dtype=np.float32) * self._real[1]
        if self._dither > 0.0:
            rng = np.random.default_rng((self._seed, int(round(t * 1000))))
            out += (rng.random(out.shape[:2], dtype=np.float32) - rng.random(out.shape[:2], dtype=np.float32))[..., None] * self._dither
        return Image.fromarray(np.clip(np.rint(out), 0, 255).astype(np.uint8), "RGB")

    def describe(self) -> str:
        return f"vignette amount={self._amount:g}" + (f" precision=float dither={self._dither:g}" if self._precise else "")


class LightSweep(LightEffect):
    """A soft diagonal band of light that crosses the frame once over the layer's span.

    >>> LightSweep(0.25, 0.5).describe()
    'light-sweep width=0.25 strength=0.5'
    """

    def __init__(self, width: float, strength: float) -> None:
        self._width, self._strength = width, strength
        self._band: Image.Image | None = None

    def apply(self, image: Image.Image, t: float, local: float) -> Image.Image:
        w, h = image.size
        if self._band is None or self._band.size != (w, h):
            self._band = Image.linear_gradient("L").rotate(90).resize((w, h), Image.BILINEAR)   # 0..255 left to right
        band = self._band
        centre = (local * (1.0 + 2 * self._width)) - self._width
        half = max(self._width / 2.0, 1e-3)
        lut = [round(255 * max(0.0, 1.0 - abs(v / 255.0 - centre) / half) * self._strength) for v in range(256)]
        light = band.point(lut)
        return ImageChops.add(image, Image.merge("RGB", (light, light, light)))

    def describe(self) -> str:
        return f"light-sweep width={self._width:g} strength={self._strength:g}"


class ChromaticOffset(LightEffect):
    """Red and blue shift apart sideways by `offset` pixels.

    >>> ChromaticOffset(3.0).describe()
    'chromatic-offset offset=3'
    """

    def __init__(self, offset: float) -> None:
        self._offset = offset

    def apply(self, image: Image.Image, t: float, local: float) -> Image.Image:
        r, g, b = image.split()
        d = round(self._offset)
        return Image.merge("RGB", (ImageChops.offset(r, -d, 0), g, ImageChops.offset(b, d, 0)))

    def describe(self) -> str:
        return f"chromatic-offset offset={self._offset:g}"
