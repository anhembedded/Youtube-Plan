"""The abstractions of the camera (VK-06)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Sequence

from ..models.camera import CameraBox, CameraKey, Crop
from .easing import Easing
from .transform import Transform

__all__ = ["Camera", "CameraFactory", "CropPath", "CropPlanner"]


class CropPlanner(ABC):
    """Turns a camera box into a crop of the picture that fits the frame.

    >>> sorted(CropPlanner.__abstractmethods__)
    ['plan', 'whole_image']
    """

    @abstractmethod
    def plan(self, box: CameraBox, image_size: tuple[int, int], frame_size: tuple[int, int]) -> Crop:
        """The crop the box shows: clamped inside the picture when the box is smaller than it, the whole picture in the frame when larger."""

    @abstractmethod
    def whole_image(self, image_size: tuple[int, int], frame_size: tuple[int, int], push: float = 0.0) -> CameraBox:
        """A box holding the whole picture fitted to the frame width, pushed in by `push` (0.04 is 4 percent)."""


class CropPath(ABC):
    """The crop of a picture over time, in scene seconds.

    >>> sorted(CropPath.__abstractmethods__)
    ['crop_at']
    """

    @abstractmethod
    def crop_at(self, t: float) -> Crop:
        """Before the first key the first crop, after the last the last. At the exact time of two keys with equal times, the earlier one when it is not the first key (as the old `move` did, which keeps frames identical, VK-30); just after it, the later one."""


class Camera(ABC):
    """One camera for one picture in one frame. Every layer that shares it (picture, spotlight, calipers) lines up (VK-06).

    >>> sorted(Camera.__abstractmethods__)
    ['crop_at', 'transform_at']
    """

    @abstractmethod
    def crop_at(self, t: float) -> Crop:
        """What the frame shows at scene time `t`."""

    @abstractmethod
    def transform_at(self, t: float) -> Transform:
        """Maps picture pixels to pixels of the frame the sampler draws."""


class CameraFactory(ABC):
    """Builds a camera from keys.

    >>> sorted(CameraFactory.__abstractmethods__)
    ['build']
    """

    @abstractmethod
    def build(self, keys: Sequence[CameraKey], image_size: tuple[int, int], frame_size: tuple[int, int], easing: Easing | None = None, curve: bool = False) -> Camera:
        """`keys` are sorted by time; `image_size` is the size of the picture the sampler will receive. `easing` joins the keys in place of the factory's own (a pan of several keys
        that must not stop at each one asks for a linear easing); `curve` joins the keys along one smooth curve instead (velocity continuous through every key, the easing is not used). `VidkitError` for no keys or unsorted keys."""
