"""Values of the artifact cut-out (VK-93)."""
from __future__ import annotations

from dataclasses import dataclass

from PIL import Image

__all__ = ["Cutout", "CutoutReport", "CutoutSettings"]


@dataclass(frozen=True)
class CutoutSettings:
    """A mask value of `opaque_from` or more counts as the object (made 255) and of `clear_to` or less as background (made 0): `birefnet-general` returns 250 to 254
    inside an object, so without this its own pixels would be recoloured (measured 2026-11-29 on four AMN-8 photographs). `erode_px` pulls the mask edge in, `defringe` removes the background colour from half-transparent edge pixels, `crop_margin` crops to the subject plus that many
    pixels (None: keep the frame). The rest are the limits of the quality report, as fractions: a subject under `min_coverage` of the frame is empty (an error), over
    `max_coverage` the background was probably kept, a detached part counts from `part_area` of the subject, and `max_soft` of half-transparent subject pixels is haze
    or shadow (starting values, to be tightened against real museum photos).

    >>> CutoutSettings().defringe
    True
    """
    erode_px: int = 0
    defringe: bool = True
    crop_margin: int | None = None
    opaque_from: int = 250
    clear_to: int = 5
    min_coverage: float = 0.005
    max_coverage: float = 0.95
    part_area: float = 0.005
    max_soft: float = 0.15

    def __post_init__(self) -> None:
        if self.erode_px < 0 or (self.crop_margin is not None and self.crop_margin < 0):
            raise ValueError("erode_px and crop_margin must be 0 or more")
        if not 0 <= self.clear_to < self.opaque_from <= 255:
            raise ValueError("the mask limits need 0 <= clear_to < opaque_from <= 255")


@dataclass(frozen=True)
class CutoutReport:
    """What the mask looks like: shares of the frame that are opaque and half transparent, the number of separate parts, the frame sides the subject touches, the
    warnings to look at, and `box` (the subject in source pixels). `core_pixels` fully opaque pixels were checked to be byte-equal to the source.

    >>> CutoutReport(0.4, 0.01, 1, (), (), (0, 0, 4, 4), 6).warnings
    ()
    """
    opaque: float
    soft: float
    parts: int
    edges: tuple[str, ...]
    warnings: tuple[str, ...]
    box: tuple[int, int, int, int]
    core_pixels: int


@dataclass(frozen=True)
class Cutout:
    """A straight-alpha RGBA picture and the report on its mask.

    >>> Cutout.__dataclass_fields__["image"].name
    'image'
    """
    image: Image.Image
    report: CutoutReport
