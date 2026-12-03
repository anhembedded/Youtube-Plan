"""CPU Pillow fallback MasterFrame layer decomposer for `vidkit.comic` (VK-157, D-116)."""
from __future__ import annotations

from PIL import Image, ImageDraw, ImageFilter

from vidkit.core import Picture

from ..contracts import LayerDecomposer
from ..models import ComicError, LayerRegion, MasterFrameSpec

__all__ = ["PillowLayerDecomposer"]


def _build_region_mask(region: LayerRegion, size: tuple[int, int], masks: dict[str, Picture]) -> Image.Image:
    w, h = size
    if region.mask_path is not None and region.name in masks:
        return masks[region.name].image.convert("RGBA").resize((w, h), Image.Resampling.LANCZOS).getchannel("A")
    if region.polygon is not None:
        mask = Image.new("L", (w, h), 0)
        pts = [(p.x * w, p.y * h) for p in region.polygon]
        ImageDraw.Draw(mask).polygon(pts, fill=255)
        return mask
    raise ComicError(f"missing mask Picture for region '{region.name}'", fix=f"load '{region.mask_path}' into masks['{region.name}']")


class PillowLayerDecomposer(LayerDecomposer):
    """Pure Pillow CPU fallback that extracts RGBA cutouts and fills bg plate via iterative box blur.

    >>> isinstance(PillowLayerDecomposer(), LayerDecomposer)
    True
    """

    def decompose(
        self,
        base: Picture,
        spec: MasterFrameSpec,
        masks: dict[str, Picture],
    ) -> tuple[Picture, tuple[Picture, ...]]:
        base_rgba = base.image.convert("RGBA")
        w, h = base_rgba.size
        bg = base_rgba.copy()
        union_mask = Image.new("L", (w, h), 0)
        cutouts: list[Picture] = []

        for region in sorted(spec.regions, key=lambda r: r.z_order):
            mask = _build_region_mask(region, (w, h), masks)
            fg = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            fg.paste(base_rgba, (0, 0), mask)
            cutouts.append(Picture(fg, base.backdrop))
            union_mask = Image.composite(Image.new("L", (w, h), 255), union_mask, mask)

        if union_mask.getbbox() is not None:
            # Fill cutout interior with backdrop + repeated soft neighborhood blur
            fill_img = Image.new("RGBA", (w, h), (*base.backdrop, 255))
            bg.paste(fill_img, (0, 0), union_mask)
            blurred = bg.filter(ImageFilter.BoxBlur(radius=max(6, round(0.03 * min(w, h)))))
            soft_mask = union_mask.filter(ImageFilter.BoxBlur(radius=4))
            bg.paste(blurred, (0, 0), soft_mask)

        return Picture(bg, base.backdrop), tuple(cutouts)
