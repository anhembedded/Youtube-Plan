"""Builds a camera by planning every key into a clamped crop."""
from __future__ import annotations

from typing import Sequence

from ..contracts.camera import Camera, CameraFactory, CropPlanner
from ..contracts.easing import Easing
from ..models.camera import CameraKey, CropKey
from ..models.errors import VidkitError
from .fixed_point_crop_path import FixedPointCropPath
from .hermite_crop_path import HermiteCropPath
from .image_camera import ImageCamera

__all__ = ["PlannedCameraFactory"]


class PlannedCameraFactory(CameraFactory):
    """Plans each `CameraKey` with `planner`, then moves between the clamped crops with `easing`. Building the path and camera is its job.

    >>> from vidkit.core import CameraBox, FocusCropPlanner, SmoothStep
    >>> f = PlannedCameraFactory(FocusCropPlanner(0.5, 1920), SmoothStep())
    >>> f.build([CameraKey(0, CameraBox(500, 500, 400))], (1000, 1000), (1080, 1920)).crop_at(0).width
    225.0
    """

    def __init__(self, planner: CropPlanner, easing: Easing) -> None:
        self._planner, self._easing = planner, easing

    def build(self, keys: Sequence[CameraKey], image_size: tuple[int, int], frame_size: tuple[int, int], easing: Easing | None = None, curve: bool = False) -> Camera:
        if not keys:
            raise VidkitError("a camera needs at least one key", fix="give the camera at least one key")
        if any(b.time < a.time for a, b in zip(keys, keys[1:])):
            raise VidkitError("camera keys are not sorted by time", fix="sort the keys by time")
        crops = [CropKey(k.time, self._planner.plan(k.box, image_size, frame_size)) for k in keys]
        path = HermiteCropPath(crops) if curve else FixedPointCropPath(crops, easing or self._easing)
        return ImageCamera(path, image_size, frame_size)
