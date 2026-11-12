"""One camera for one picture in one frame."""
from __future__ import annotations

from ..contracts.camera import Camera, CropPath
from ..models.camera import Crop
from .affine import Affine

__all__ = ["ImageCamera"]


class ImageCamera(Camera):
    """Picture pixels map to frame pixels by scaling `frame width / crop width` and shifting by the crop's corner.

    >>> from vidkit.core import CropKey, FixedPointCropPath, LinearEasing
    >>> cam = ImageCamera(FixedPointCropPath([CropKey(0, Crop(10, 20, 100))], LinearEasing()), (400, 400), (200, 400))
    >>> cam.transform_at(0).apply_point(10, 20)
    (0.0, 0.0)
    """

    def __init__(self, path: CropPath, image_size: tuple[int, int], frame_size: tuple[int, int]) -> None:
        self._path, self._image, self._frame = path, image_size, frame_size

    def crop_at(self, t: float) -> Crop:
        return self._path.crop_at(t)

    def transform_at(self, t: float) -> Affine:
        c = self.crop_at(t)
        s = self._frame[0] / c.width
        return Affine(s, 0.0, -c.left * s, 0.0, s, -c.top * s)
