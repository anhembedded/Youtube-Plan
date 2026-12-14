"""Port: the pixels of the pictures of a video, after their tone (VK-164)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models.video_project import VideoProject

__all__ = ["PictureSizer"]


class PictureSizer(ABC):
    """Measures pictures; a ratio frame is laid on the measured size.

    >>> sorted(PictureSizer.__abstractmethods__)
    ['sizes']
    """

    @abstractmethod
    def sizes(self, files: dict[str, str], tones: dict, project: VideoProject, file: str) -> dict[str, tuple[int, int]]:
        """`(width, height)` of each picture by VA id; `files` are relative to the images folder of the project; `VidkitError` for a missing or too large file or a bad tone."""
