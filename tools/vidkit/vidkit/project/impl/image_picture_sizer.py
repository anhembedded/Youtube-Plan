"""Measures timeline pictures without decoding their raster (VK-164)."""
from __future__ import annotations

from vidkit.core import VidkitError
from vidkit.niche import ImageSource

from ..contracts.picture_sizer import PictureSizer
from ..models.video_project import VideoProject
from .picture_tones import picture_tone, tone_error

__all__ = ["ImagePictureSizer"]


class ImagePictureSizer(PictureSizer):
    """The size is that of the toned picture, so a crop in `picture_tones` changes it as the drawing does.

    >>> ImagePictureSizer.sizes.__name__
    'sizes'
    """

    def __init__(self, images: ImageSource) -> None:
        self._images = images

    def sizes(self, files: dict[str, str], tones: dict, project: VideoProject, file: str) -> dict[str, tuple[int, int]]:
        for va in tones:
            if va not in files:
                raise VidkitError(f"picture_tones names {va!r}, which is not in `pictures`", file=file, fix="use a VA id of the `pictures` table")
        sizes = {}
        for va, name in files.items():
            size = self._images.size(project.images / name)
            tone = picture_tone(va, tones, file)
            try:
                sizes[va] = size if tone is None else tone.output_size(size)
            except VidkitError as exc:
                raise tone_error(va, file, exc) from exc
        return sizes
