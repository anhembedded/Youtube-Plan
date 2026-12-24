"""Access to a picture whose pixels are supplied on demand."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models.types import Colour, Frame, Picture

__all__ = ["PictureReference"]


class PictureReference(ABC):
    """A picture whose dimensions are available before it is decoded (VK-164, VK-168).

    >>> sorted(PictureReference.__abstractmethods__)
    ['resolve', 'size', 'with_backdrop']
    """

    @property
    @abstractmethod
    def size(self) -> tuple[int, int]:
        """Size available without loading pixel data."""

    @abstractmethod
    def resolve(self) -> Picture:
        """Load the source pixels and their backdrop."""

    @abstractmethod
    def with_backdrop(self, colour: Colour) -> PictureReference:
        """Use a different backdrop without loading pixels."""

    @property
    def image(self) -> Frame:
        return self.resolve().image

    @property
    def backdrop(self) -> Colour:
        return self.resolve().backdrop

    @property
    def array(self) -> object | None:
        return self.resolve().array
