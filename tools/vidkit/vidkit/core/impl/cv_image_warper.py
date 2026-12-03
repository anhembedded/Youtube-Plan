"""The OpenCV warper: the same map as Pillow, several times faster on a large picture (VK-155, D-205 section 3.2, owner Q-054)."""
from __future__ import annotations

from PIL import Image

try:
    import cv2
    import numpy as np
except ImportError:
    cv2 = None
    np = None

from ..contracts.image_warper import ImageWarper
from ..contracts.transform import Transform
from .affine import Affine
from .pillow_image_warper import PillowImageWarper

__all__ = ["CvImageWarper"]


class CvImageWarper(ImageWarper):
    """`cv2.warpAffine` with `INTER_CUBIC` on a premultiplied copy; a shrink of 2 or more averages blocks first with `INTER_AREA`, as the Pillow warper does. The pixels
    differ slightly from Pillow's (mean about 0.2 to 0.5 of 255 on a test picture, S1-2); the warper falls back to Pillow when OpenCV or a plain `Affine` is missing.

    >>> out = CvImageWarper().warp(Affine.translate(1.5, 0), Image.new("RGBA", (4, 4), (255, 0, 0, 255)), (8, 4))
    >>> (out.size, out.getpixel((0, 0))[3])
    ((8, 4), 0)
    """

    def __init__(self) -> None:
        self._fallback = PillowImageWarper()

    def warp(self, transform: Transform, image: Image.Image, size: tuple[int, int]) -> Image.Image:
        if cv2 is None or not isinstance(transform, Affine):
            return self._fallback.warp(transform, image, size)
        arr = cv2.cvtColor(np.asarray(image.convert("RGBA")), cv2.COLOR_RGBA2mRGBA)
        det = transform.a * transform.e - transform.b * transform.d
        # Reduce independently on each axis; a narrow image can still need
        # substantial reduction along its long axis.
        fx = min(max(1, int(1 / max(abs(transform.a), abs(transform.d), 1e-12))), arr.shape[1])
        fy = min(max(1, int(1 / max(abs(transform.b), abs(transform.e), 1e-12))), arr.shape[0])
        m = transform
        if fx >= 2 or fy >= 2:
            h, w = arr.shape[:2]
            out_w, out_h = max(1, (w + fx - 1) // fx), max(1, (h + fy - 1) // fy)
            arr = cv2.resize(arr, (out_w, out_h), interpolation=cv2.INTER_AREA)
            m = Affine.scale(w / out_w, h / out_h).then(transform)
        inv = m.inverse()
        matrix = np.array([[inv.a, inv.b, inv.c + 0.5 * (inv.a + inv.b - 1)], [inv.d, inv.e, inv.f + 0.5 * (inv.d + inv.e - 1)]], dtype=np.float64)   # Pillow maps pixel centres, OpenCV pixel corners
        out = cv2.warpAffine(arr, matrix, size, flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
        return Image.fromarray(cv2.cvtColor(out, cv2.COLOR_mRGBA2RGBA), "RGBA")
