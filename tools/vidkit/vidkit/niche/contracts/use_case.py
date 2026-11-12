"""The abstract use case: data in, scene out (VK-37)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.scene import Scene

__all__ = ["UseCase"]


class UseCase(ABC):
    """Builds a scene from a request: data in, scene out; one subclass per situation (single object, comparison, map journey, archive photo, timeline).

    >>> sorted(UseCase.__abstractmethods__)
    ['build']
    """

    @abstractmethod
    def build(self, request) -> Scene:
        """A scene for the request (each use case reads its own request type); `VidkitError` when the request cannot make a scene."""
