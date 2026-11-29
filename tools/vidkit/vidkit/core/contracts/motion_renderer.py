"""Renderer-independent motion graphics bridge contracts (VK-91)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Collection
from pathlib import Path

__all__ = ["MotionCache", "MotionRenderer"]


class MotionRenderer(ABC):
    """Port for an external programmable motion-graphics renderer producing lossless PNG sequences (VK-91).

    >>> sorted(MotionRenderer.__abstractmethods__)
    ['component_version', 'render_sequence', 'render_still']
    """

    @abstractmethod
    def component_version(self, component: str) -> str:
        """Semantic version string of `component`, or `VidkitError` if unknown."""

    def source_digest(self) -> str:
        """Optional content hash of renderer implementation source files for cache invalidation."""
        return ""

    def render_settings(self) -> dict:
        """Settings that can change the pixels (for example the GL backend); they are part of the cache key (VK-96)."""
        return {}

    @abstractmethod
    def render_sequence(self, request: dict, output_dir: Path) -> Path:
        """Render 0-based PNG sequence `000000.png`.. and `bridge-manifest.json` into `output_dir`."""

    @abstractmethod
    def render_still(self, request: dict, output_path: Path, frame: int = 0) -> Path:
        """Render a single preview PNG for `frame` (0-based) to `output_path`."""


class MotionCache(ABC):
    """Content-addressed cache for rendered motion-graphics PNG sequences and stills (VK-91).

    >>> sorted(MotionCache.__abstractmethods__)
    ['prune', 'resolve_sequence']
    """

    @abstractmethod
    def resolve_sequence(self, request: dict) -> Path:
        """Return cached or freshly rendered PNG sequence folder matching `request`."""

    def resolve_still(self, request: dict, frame: int = 0) -> Path:
        """Return cached or freshly rendered single-frame PNG for fast `video-frame` preview."""
        folder = self.resolve_sequence(request)
        return folder / f"{max(0, frame):06d}.png"

    @abstractmethod
    def prune(self, max_entries: int | None = None, max_bytes: int | None = None, pinned: Collection[Path] = ()) -> int:
        """Remove least-recently-used sequence folders exceeding the limits (None: no limit), never one of `pinned` nor one another build may still be using; return
        the count removed (VK-95)."""
