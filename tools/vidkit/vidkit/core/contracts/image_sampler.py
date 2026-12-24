"""The abstract sampler that draws a crop of a picture into a frame (VK-07)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models.camera import Crop
from ..models.patch import ImagePatch
from ..models.types import Picture
from .picture_reference import PictureReference

__all__ = ["ImageSampler"]


class ImageSampler(ABC):
    """Draws what a crop of a picture looks like in a frame of the given size.

    >>> sorted(ImageSampler.__abstractmethods__)
    ['sample']
    """

    @abstractmethod
    def sample(self, picture: Picture | PictureReference, crop: Crop, frame_size: tuple[int, int]) -> ImagePatch:
        """An opaque ImagePatch of frame_size at (0, 0) with opaque=True. A picture with transparency is laid on its backdrop colour; what lies outside the picture is the
        backdrop colour. The result depends only on the arguments, never on earlier calls (VK-01)."""

    def sample_uncached(self, picture: Picture | PictureReference, crop: Crop, frame_size: tuple[int, int]) -> ImagePatch:
        """Like `sample`, without inserting transient frames (e.g. FX-17) into the sampler's cache (PRB-15, EPIC-016I)."""
        return self.sample(picture, crop, frame_size)

    def clear_cache(self) -> None:
        """Clears transient cached intermediate representations (PRB-5, EPIC-016F)."""
        pass
