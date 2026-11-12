"""The abstract sampler that draws a crop of a picture into a frame (VK-07)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models.camera import Crop
from ..models.types import Frame, Picture

__all__ = ["ImageSampler"]


class ImageSampler(ABC):
    """Draws what a crop of a picture looks like in a frame of the given size.

    >>> sorted(ImageSampler.__abstractmethods__)
    ['sample']
    """

    @abstractmethod
    def sample(self, picture: Picture, crop: Crop, frame_size: tuple[int, int]) -> Frame:
        """An opaque RGBA frame of `frame_size`. A picture with transparency is laid on its backdrop colour; what lies outside the picture is the
        backdrop colour. The result depends only on the arguments, never on earlier calls (VK-01)."""
