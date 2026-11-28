"""FX-17: a short piece of archive film or lossless PNG motion sequence played in the frame (VK-63, VK-91)."""
from __future__ import annotations

from collections import OrderedDict
import random

from PIL import Image, ImageChops, ImageDraw

from vidkit.core import Affine, Canvas, Crop, Ctx, FootageClip, ImagePatch, ImageSampler, Picture, Rect, Span, VidkitError
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay

__all__ = ["FootageLayer"]

FITS = ("cover", "contain")
TILE = 256                        # side of the grain tile in pixels


class FootageLayer(Overlay):
    """Plays `clip` from its first frame at the start of `span`, `speed` clip seconds for each scene second; frame `i` of the clip is shown at `span[0] + i / (speed * clip.fps)`.
    When `transparent=True`, straight-RGBA frames are warped with `Affine` and alpha-composited onto `canvas` without black-flattening (VK-91); when `False` (default), opaque behavior is unchanged.

    >>> FootageLayer(None, None, "NARA", (0.0, 2.0)).fx_id
    'FX-17'
    """
    fx_id, title = "FX-17", "Footage clip"
    text = ""

    @property
    def kind(self) -> LayerKind:
        return LayerKind.OVERLAY if (self._rect is not None or self._transparent) and not self._source else LayerKind.IMAGE

    def __init__(self, clip: FootageClip, sampler: ImageSampler, source: str, span: Span | tuple[float, float], speed: float = 1.0, fit: str = "cover",
                 focus: tuple[float, float] = (0.5, 0.5), push: float = 0.0, grain: float = 0.0, vignette: float = 0.0, fade: tuple[float, float] = (0.0, 0.0), seed: int = 0,
                 rect: tuple[float, float, float, float] | None = None, border: bool = True, transparent: bool = False) -> None:
        if span[1] <= span[0]:
            raise VidkitError(f"FX-17 needs a span that ends after it starts, got {span}", fix="write `span` as [from, to] with to after from")
        if speed <= 0 or fit not in FITS or not all(0.0 <= v <= 1.0 for v in (*focus, grain, vignette)) or min(fade) < 0 or sum(fade) > span[1] - span[0]:
            raise VidkitError(f"FX-17 needs a speed above 0, a fit of {' or '.join(FITS)}, a focus, grain and vignette between 0 and 1 and fades that fit the span, got speed {speed}, "
                              f"fit {fit!r}, focus {focus}, grain {grain}, vignette {vignette}, fade {fade}", fix="use `speed` 1, `fit` cover, `grain` 0.05, `vignette` 0.3, `fade` 0.5")
        if rect is not None:
            if len(rect) != 4 or not (0.0 <= rect[0] < rect[2] <= 1.0 and 0.0 <= rect[1] < rect[3] <= 1.0):
                raise VidkitError(f"FX-17 `rect` is {rect}", fix="write rect as [x0, y0, x1, y1] between 0 and 1 with x1 > x0 and y1 > y0")
            rect = tuple(float(v) for v in rect)
        self._clip, self._sampler, self._source, self._span, self._speed, self._fit = clip, sampler, source, Span.from_value(span), speed, fit
        self._focus, self._push, self._grain, self._vignette, self._fade = focus, push, grain, vignette, fade
        self._rect, self._border, self._transparent = rect, border, bool(transparent)
        self._tile = self._grain_tile(grain, seed) if grain > 0 else None
        self._vignette_cache: OrderedDict = OrderedDict()

    @staticmethod
    def _grain_tile(grain: float, seed: int) -> Image.Image:
        """A square of grey noise around mid grey, drawn from `seed` alone."""
        rng, sigma = random.Random(seed), grain * 64.0
        return Image.frombytes("L", (TILE, TILE), bytes(min(255, max(0, round(rng.gauss(128, sigma)))) for _ in range(TILE * TILE)))

    @property
    def moving(self) -> bool:
        return True

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source(self) -> str:
        return self._source

    @property
    def fit(self) -> str:
        """How the clip fits the frame: `'cover'` or `'contain'`."""
        return self._fit

    @property
    def seconds_needed(self) -> float:
        """Seconds of the clip the span plays."""
        return (self._span[1] - self._span[0]) * self._speed

    def amount(self, t: float) -> float:
        start, end = self._span
        if not start <= t < end:
            return 0.0
        fin, fout = self._fade
        return min(1.0, (t - start) / fin if fin else 1.0, (end - t) / fout if fout else 1.0)

    def index(self, t: float) -> int:
        """The clip frame shown at scene time `t`."""
        return max(0, min(self._clip.frames - 1, int((t - self._span[0]) * self._speed * self._clip.fps + 1e-6)))

    def _crop(self, size: tuple[int, int], frame: tuple[int, int], t: float) -> Crop:
        (w, h), (iw, ih) = size, frame
        fit = min if self._fit == "cover" else max
        zoom = max(1.0 + self._push * (t - self._span[0]), 0.1)
        cw = fit(iw, ih * w / h) / zoom
        ch = cw * h / w
        spots = [(self._focus[0] * iw - cw / 2, iw - cw), (self._focus[1] * ih - ch / 2, ih - ch)]
        left, top = ((max(0.0, min(want, room)) if room >= 0 and self._fit == "cover" else room / 2) for want, room in spots)
        return Crop(left, top, cw)

    def _shade(self, image: Image.Image, n: int) -> Image.Image:
        if self._tile is not None:
            noise = Image.new("L", image.size, 128)
            ox, oy = (n * 97) % TILE, (n * 61) % TILE
            for y in range(-oy, image.size[1], TILE):
                for x in range(-ox, image.size[0], TILE):
                    noise.paste(self._tile, (x, y))
            image = ImageChops.add(image, Image.merge("RGB", (noise, noise, noise)), 1.0, -128)
        if self._vignette > 0:
            hit = self._vignette_cache.get(image.size)
            if hit is not None:
                self._vignette_cache.move_to_end(image.size)
                mask, black = hit
            else:
                ramp = Image.radial_gradient("L").resize(image.size, Image.BILINEAR)
                mask = ramp.point(lambda v: round(self._vignette * max(0, v - 96) * 255 / 159))
                black = Image.new("RGB", image.size, (0, 0, 0))
                self._vignette_cache[image.size] = (mask, black)
                while len(self._vignette_cache) > 2:
                    self._vignette_cache.popitem(last=False)
            image = Image.composite(black, image, mask)
        return image

    def bounds(self, t: float, ctx: Ctx, size: tuple[int, int]) -> Rect | None:
        if self.amount(t) <= 0:
            return None
        w, h = size
        if self._rect is None:
            return Rect(0, 0, w, h)
        x0, y0, x1, y1 = self._rect
        return Rect(round(x0 * w), round(y0 * h), round(x1 * w), round(y1 * h))

    def text_rects(self, ctx: Ctx, size: tuple[int, int]) -> list[tuple[str, Rect]]:
        """Pixel bounding boxes of motion layout elements exported in `bridge-manifest.json` (VK-91)."""
        boxes = self._clip.layout_boxes() if self._clip is not None else ()
        if not boxes:
            return []
        w, h = size
        rx0, ry0, rx1, ry1 = self._rect if self._rect is not None else (0.0, 0.0, 1.0, 1.0)
        pw, ph = (rx1 - rx0) * w, (ry1 - ry0) * h
        ox, oy = rx0 * w, ry0 * h
        out: list[tuple[str, Rect]] = []
        for entry in boxes:
            bx0, by0, bx1, by1 = entry["box"]
            out.append((str(entry["id"]), Rect(round(ox + bx0 * pw), round(oy + by0 * ph), round(ox + bx1 * pw), round(oy + by1 * ph))))
        return out

    def _draw_transparent(self, canvas: Canvas, frame: Image.Image, n: int, t: float, a: float, ctx: Ctx) -> None:
        if a <= 0:
            return
        w, h = canvas.size
        px0, py0, rw, rh = (0, 0, w, h)
        if self._rect is not None:
            x0, y0, x1, y1 = self._rect
            px0, py0 = round(x0 * w), round(y0 * h)
            rw, rh = max(2, round(x1 * w) - px0), max(2, round(y1 * h) - py0)
        crop = self._crop((rw, rh), frame.size, t)
        if crop.left == 0 and crop.top == 0 and abs(crop.width - rw) < 1e-6 and frame.size == (rw, rh):
            warped = frame.convert("RGBA")
        else:
            warped = Affine.translate(-crop.left, -crop.top).then(Affine.scale(rw / crop.width)).warp(frame.convert("RGBA"), (rw, rh))
        if self._tile is not None or self._vignette > 0:
            rgb = self._shade(warped.convert("RGB"), n)
            warped = Image.merge("RGBA", (*rgb.split(), warped.getchannel("A")))
        if self._rect is not None and self._border:
            bw = max(1, round(2 * w / ctx.theme.reference_width))
            ImageDraw.Draw(warped).rectangle((0, 0, rw - 1, rh - 1), outline=ctx.theme.accent + (255,), width=bw)
        canvas.composite(ImagePatch(warped, (px0, py0), False, None, canvas.size), a)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a <= 0 and (self._rect is not None or self._transparent):
            return
        n = self.index(t)
        frame = self._clip.frame(n)
        if self._transparent:
            self._draw_transparent(canvas, frame, n, t, a, ctx)
            return
        if self._fills_canvas(frame, canvas.size, t):
            self._put(canvas, self._shade(frame, n), a)
            return
        picture = Picture(frame if frame.mode in ("RGB", "RGBA") else frame.convert("RGB"), (0, 0, 0))
        if self._rect is not None:
            w, h = canvas.size
            x0, y0, x1, y1 = self._rect
            px0, py0, px1, py1 = round(x0 * w), round(y0 * h), round(x1 * w), round(y1 * h)
            rw, rh = max(2, px1 - px0), max(2, py1 - py0)
            sampled = self._sampler.sample_uncached(picture, self._crop((rw, rh), frame.size, t), (rw, rh))
            rgb = sampled.image if sampled.image.mode == "RGB" else sampled.convert("RGB")
            shown = self._shade(rgb, n).convert("RGBA")
            if self._border:
                bw = max(1, round(2 * w / ctx.theme.reference_width))
                ImageDraw.Draw(shown).rectangle((0, 0, rw - 1, rh - 1), outline=ctx.theme.accent + (255,), width=bw)
            canvas.composite(ImagePatch(shown, (px0, py0), False, None, canvas.size), a)
            return
        sampled = self._sampler.sample_uncached(picture, self._crop(canvas.size, frame.size, t), canvas.size)
        rgb = sampled.image if sampled.image.mode == "RGB" else sampled.convert("RGB")
        self._put(canvas, self._shade(rgb, n), a)

    def _fills_canvas(self, frame: Image.Image, size: tuple[int, int], t: float) -> bool:
        """True when sampling would only copy the frame: opaque, whole-frame, same size and an identity crop (VK-97)."""
        if self._rect is not None or frame.mode != "RGB" or frame.size != size:
            return False
        crop = self._crop(size, frame.size, t)
        return abs(crop.left) < 1e-9 and abs(crop.top) < 1e-9 and abs(crop.width - size[0]) < 1e-9

    @staticmethod
    def _put(canvas: Canvas, shown: Image.Image, a: float) -> None:
        if a >= 1.0:
            canvas.paste(shown, (0, 0))
        else:
            canvas.composite(shown.convert("RGBA"), a)

    def footage_clips(self) -> tuple[FootageClip, ...]:
        return () if self._clip is None else (self._clip,)

    def clear_cache(self) -> None:
        """Clears transient sampler and vignette caches (PRB-5, EPIC-016F, EPIC-016H)."""
        self._sampler.clear_cache()
        self._vignette_cache.clear()
