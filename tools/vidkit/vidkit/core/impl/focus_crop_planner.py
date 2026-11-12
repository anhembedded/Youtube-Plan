"""The crop rule of the channel: the focal point sits on a line above the subtitles (D-029)."""
from __future__ import annotations

from ..contracts.camera import CropPlanner
from ..models.camera import CameraBox, Crop

__all__ = ["FocusCropPlanner"]


class FocusCropPlanner(CropPlanner):
    """The `rect_of` and `wide` of the old render_lib. The focal point lands at `focus_fraction` of the frame height when the frame is
    `reference_height` high, and at the middle (0.5) for any other frame (a split-screen half, for example).

    >>> p = FocusCropPlanner(0.5, 1920)
    >>> p.plan(CameraBox(500, 500, 400), (1000, 1000), (1080, 1920))
    Crop(left=387.5, top=300.0, width=225.0)
    """

    def __init__(self, focus_fraction: float, reference_height: int) -> None:
        self._focus, self._ref = focus_fraction, reference_height

    def _fraction(self, frame_size: tuple[int, int]) -> float:
        return self._focus if frame_size[1] == self._ref else 0.5

    def plan(self, box: CameraBox, image_size: tuple[int, int], frame_size: tuple[int, int]) -> Crop:
        (iw, ih), (w, h) = image_size, frame_size
        if min(iw, ih, w, h) <= 0:
            raise ValueError("sizes must be above 0")
        cw, ch = box.height * w / h, box.height
        left = min(max(box.cx - cw / 2, min(0, iw - cw)), max(0, iw - cw))
        top = box.cy - ch * self._fraction(frame_size)
        top = min(max(top, min(0, ih - ch)), max(0, ih - ch))
        return Crop(left, top, cw)

    def whole_image(self, image_size: tuple[int, int], frame_size: tuple[int, int], push: float = 0.0) -> CameraBox:
        (iw, ih), (w, h) = image_size, frame_size
        if min(iw, ih, w, h) <= 0:
            raise ValueError("sizes must be above 0")
        if push <= -1:
            raise ValueError("push must be above -1")
        ch = iw * h / w / (1 + push)
        return CameraBox(iw / 2, ih / 2 + ch * (self._fraction(frame_size) - 0.5), ch)
