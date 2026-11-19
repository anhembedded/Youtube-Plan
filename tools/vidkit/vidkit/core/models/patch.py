"""An image patch positioned at integer coordinates on a canvas (VK-05, PRB-4)."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from PIL import Image

from .rect import Rect

__all__ = ["ImagePatch"]


@dataclass(frozen=True)
class ImagePatch:
    """An immutable image patch positioned at integer coordinates on a canvas (VK-05).

    >>> from PIL import Image
    >>> patch = ImagePatch(Image.new("RGBA", (10, 10)), (0, 0))
    >>> patch.width, patch.height
    (10, 10)

    Attributes:
        image: Pixel data as an RGBA or RGB Pillow Image.
        position: Top-left integer coordinates (x, y) on the canvas.
        opaque: Whether all pixels in the patch have alpha 255 (enabling direct blit).
        ink_bounds: Precomputed bounding box of ink pixels with alpha > 32, or None.
        full_size: Optional canvas size (width, height) the patch was planned for.
    """
    image: Image.Image
    position: tuple[int, int]
    opaque: bool = False
    ink_bounds: Rect | None = None
    full_size: tuple[int, int] | None = None

    def __post_init__(self) -> None:
        if not (isinstance(self.position, tuple) and len(self.position) == 2 and all(isinstance(v, int) for v in self.position)):
            raise ValueError(f"ImagePatch position must be a tuple of 2 ints, got {self.position!r}")

    @property
    def width(self) -> int:
        return self.image.width

    @property
    def height(self) -> int:
        return self.image.height

    @property
    def size(self) -> tuple[int, int]:
        return self.image.size

    @property
    def mode(self) -> str:
        return self.image.mode

    @property
    def im(self) -> Any:
        return getattr(self.image, "im", None)

    @property
    def empty(self) -> bool:
        return self.width == 0 or self.height == 0

    def convert(self, *args, **kwargs) -> Image.Image:
        return self.image.convert(*args, **kwargs)

    def crop(self, *args, **kwargs) -> Image.Image:
        return self.image.crop(*args, **kwargs)

    def resize(self, *args, **kwargs) -> Image.Image:
        return self.image.resize(*args, **kwargs)

    def getbbox(self) -> tuple[int, int, int, int] | None:
        """Canvas-space bounding box of non-zero pixels."""
        b = self.image.getbbox()
        if b is None:
            return None
        px, py = self.position
        return (px + b[0], py + b[1], px + b[2], py + b[3])

    def getpixel(self, xy: tuple[int, int]) -> tuple[int, ...]:
        """Inspect pixel in canvas-space coordinates."""
        px, py = self.position
        lx, ly = xy[0] - px, xy[1] - py
        if 0 <= lx < self.width and 0 <= ly < self.height:
            pixel = self.image.getpixel((lx, ly))
            if (self.opaque or self.image.mode == "RGB") and isinstance(pixel, tuple) and len(pixel) == 3:
                return pixel + (255,)
            return pixel
        return (0, 0, 0, 0)

    def tobytes(self) -> bytes:
        return self.to_image().tobytes()

    def to_image(self, size: tuple[int, int] | None = None) -> Image.Image:
        """Reconstructs a full-frame RGBA Image for legacy consumers."""
        pos_x, pos_y = self.position
        if size is not None:
            tw, th = size
        elif self.full_size is not None:
            tw, th = self.full_size
        else:
            tw = max(1, pos_x + self.width if pos_x >= 0 else self.width)
            th = max(1, pos_y + self.height if pos_y >= 0 else self.height)
        out = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
        if not self.empty:
            dest_x, dest_y = max(0, pos_x), max(0, pos_y)
            src_x = max(0, -pos_x)
            src_y = max(0, -pos_y)
            sub_w = min(self.width - src_x, tw - dest_x)
            sub_h = min(self.height - src_y, th - dest_y)
            if sub_w > 0 and sub_h > 0:
                sub = self.image if (src_x == 0 and src_y == 0 and sub_w == self.width and sub_h == self.height) else self.image.crop((src_x, src_y, src_x + sub_w, src_y + sub_h))
                if self.opaque or sub.mode == "RGB":
                    out.paste(sub, (dest_x, dest_y))
                else:
                    out.alpha_composite(sub if sub.mode == "RGBA" else sub.convert("RGBA"), (dest_x, dest_y))
        return out

    def composite_onto(self, target: Image.Image, opacity: float = 1.0) -> None:
        """Composite this patch directly onto another Pillow Image (e.g. intermediate fx layers)."""
        if self.empty or opacity <= 0.0:
            return
        tw, th = target.size
        pos_x, pos_y = self.position
        dest_x, dest_y = max(0, pos_x), max(0, pos_y)
        src_x = max(0, -pos_x)
        src_y = max(0, -pos_y)
        sub_w = min(self.width - src_x, tw - dest_x)
        sub_h = min(self.height - src_y, th - dest_y)
        if sub_w <= 0 or sub_h <= 0:
            return
        sub = self.image if (src_x == 0 and src_y == 0 and sub_w == self.width and sub_h == self.height) else self.image.crop((src_x, src_y, src_x + sub_w, src_y + sub_h))
        if self.opaque and opacity >= 1.0:
            target.paste(sub, (dest_x, dest_y))
            return
        if sub.mode != "RGBA":
            sub = sub.convert("RGBA")
        if opacity < 1.0:
            sub = sub.copy()
            sub.putalpha(sub.getchannel("A").point(lambda v: round(v * max(0.0, opacity))))
        target.alpha_composite(sub, (dest_x, dest_y))
