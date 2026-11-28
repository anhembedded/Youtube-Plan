"""The abstract footage source: a short run of frames cut out of a video file (VK-63)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from PIL import Image

__all__ = ["FootageClip", "FootageSource"]


class FootageClip(ABC):
    """A run of frames at a fixed rate; frame `i` is the picture at `i / fps` seconds after the start of the run.

    >>> sorted(FootageClip.__abstractmethods__)
    ['fps', 'frame', 'frames', 'size']
    """

    @property
    @abstractmethod
    def size(self) -> tuple[int, int]:
        """Width and height of every frame in pixels."""

    @property
    @abstractmethod
    def fps(self) -> float:
        """Frames per second of the run."""

    @property
    @abstractmethod
    def frames(self) -> int:
        """How many frames the run has (at least one)."""

    @abstractmethod
    def frame(self, index: int) -> Image.Image:
        """The RGB or straight-RGBA picture of frame `index`; an index outside the run gives its nearest frame. The result depends only on the arguments (VK-01)."""

    def prepare(self) -> Path | None:
        """Make every frame of the run ready before frames are drawn (VK-95); return the cache folder the run now depends on, or None when it needs none."""
        return None

    def layout_boxes(self) -> tuple[dict, ...]:
        """Normalized `[x0, y0, x1, y1]` layout bounding boxes exported by a motion renderer for QA overlap checks (VK-91)."""
        return ()


class FootageSource(ABC):
    """Opens a clip of a video file as a run of frames.

    >>> sorted(FootageSource.__abstractmethods__)
    ['open']
    """

    @abstractmethod
    def open(self, path: Path, start: float, seconds: float, fps: float) -> FootageClip:
        """The run of frames of `path` from second `start` for up to `seconds`, sampled at `fps`; a file that ends sooner gives a shorter run. A file that cannot be
        read, or a start past its end, is a `VidkitError` that names the file and how to fix it."""
