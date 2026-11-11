"""The abstractions of the build pipeline."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from vidkit.core import MediaFacts

from ..models.build import BuildRequest, BuildResult

__all__ = ["ClipBuilder", "ManifestWriter"]


class ManifestWriter(ABC):
    """Writes the build manifest (schema 1).

    >>> sorted(ManifestWriter.__abstractmethods__)
    ['write']
    """

    @abstractmethod
    def write(self, path: Path, video: Path, facts: MediaFacts) -> Path:
        """Write the manifest for `video` to `path` and return `path`."""


class ClipBuilder(ABC):
    """Builds one clip from a request.

    >>> sorted(ClipBuilder.__abstractmethods__)
    ['build']
    """

    @abstractmethod
    def build(self, request: BuildRequest) -> BuildResult:
        """Run the slice: scene, lint, render, check, manifest; raises VidkitError on failure."""
