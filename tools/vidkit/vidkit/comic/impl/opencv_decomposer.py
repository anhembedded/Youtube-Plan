"""OpenCV-accelerated MasterFrame layer decomposer with Pillow fallback (VK-157, D-116)."""
from __future__ import annotations

from PIL import Image

from vidkit.core import Picture

from ..contracts import LayerDecomposer
from ..models import MasterFrameSpec
from .pillow_decomposer import PillowLayerDecomposer, _build_region_mask

try:
    import cv2
    import numpy as np
except ImportError:  # pragma: no cover - CPU fallback verified via PillowLayerDecomposer
    cv2 = None  # type: ignore[assignment]
    np = None  # type: ignore[assignment]

__all__ = ["OpenCvLayerDecomposer"]


class OpenCvLayerDecomposer(LayerDecomposer):
    """Uses OpenCV Navier-Stokes inpainting when available, falling back to `PillowLayerDecomposer`.

    >>> isinstance(OpenCvLayerDecomposer(), LayerDecomposer)
    True
    """

    def decompose(
        self,
        base: Picture,
        spec: MasterFrameSpec,
        masks: dict[str, Picture],
    ) -> tuple[Picture, tuple[Picture, ...]]:
        if cv2 is None or np is None:
            return PillowLayerDecomposer().decompose(base, spec, masks)

        base_rgba = base.image.convert("RGBA")
        w, h = base_rgba.size
        union_mask = np.zeros((h, w), dtype=np.uint8)
        cutouts: list[Picture] = []
        max_rad = 3

        for region in sorted(spec.regions, key=lambda r: r.z_order):
            mask_l = _build_region_mask(region, (w, h), masks)
            fg = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            fg.paste(base_rgba, (0, 0), mask_l)
            cutouts.append(Picture(fg, base.backdrop))
            union_mask = np.maximum(union_mask, np.array(mask_l, dtype=np.uint8))
            max_rad = max(max_rad, round(region.inpaint_radius_ratio * min(w, h)))

        if np.any(union_mask > 0):
            bgr = cv2.cvtColor(np.array(base_rgba.convert("RGB")), cv2.COLOR_RGB2BGR)
            inpainted = cv2.inpaint(bgr, union_mask, max_rad, cv2.INPAINT_NS)
            bg_rgb = Image.fromarray(cv2.cvtColor(inpainted, cv2.COLOR_BGR2RGB)).convert("RGBA")
        else:
            bg_rgb = base_rgba.copy()

        return Picture(bg_rgb, base.backdrop), tuple(cutouts)
