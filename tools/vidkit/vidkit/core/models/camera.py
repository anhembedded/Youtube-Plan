"""Values of the camera: a viewing box, a crop of the picture, and their keys in time."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = ["CameraBox", "CameraKey", "Crop", "CropKey"]


@dataclass(frozen=True)
class CameraBox:
    """What the camera looks at: the focal point and the height of the view, in pixels of the real picture.

    >>> CameraBox(cx=700, cy=400, height=900).height
    900
    """
    cx: float
    cy: float
    height: float

    def __post_init__(self) -> None:
        if self.height <= 0:
            raise ValueError("a camera box needs a height above 0")


@dataclass(frozen=True)
class Crop:
    """The part of the picture a frame shows: left, top and width in picture pixels (the height follows the frame's aspect).

    >>> Crop(left=10, top=20, width=500).width
    500
    """
    left: float
    top: float
    width: float

    def __post_init__(self) -> None:
        if self.width <= 0:
            raise ValueError("a crop needs a width above 0")


@dataclass(frozen=True)
class CameraKey:
    """A camera box at a time, in scene seconds.

    >>> CameraKey(0.0, CameraBox(1, 1, 1)).time
    0.0
    """
    time: float
    box: CameraBox


@dataclass(frozen=True)
class CropKey:
    """A crop at a time, in scene seconds.

    >>> CropKey(1.5, Crop(0, 0, 1)).time
    1.5
    """
    time: float
    crop: Crop
