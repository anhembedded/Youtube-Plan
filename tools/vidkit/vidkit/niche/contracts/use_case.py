"""The abstract use case: data in, scene out (VK-37)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.scene import Scene

from ..models.requests import SingleObjectRequest

__all__ = ["UseCase"]


class UseCase(ABC):
    """Builds a scene from a request.

    >>> sorted(UseCase.__abstractmethods__)
    ['build']
    """

    @abstractmethod
    def build(self, request: SingleObjectRequest) -> Scene:
        """A scene for the request."""
