"""Measures the pictures of a video by loading them and applying their tone (VK-164)."""
from __future__ import annotations

from vidkit.core import VidkitError
from vidkit.niche import ImageSource

from ..contracts.picture_sizer import PictureSizer
from ..models.video_project import VideoProject
from .picture_tones import toned_picture

__all__ = ["ImagePictureSizer"]


class ImagePictureSizer(PictureSizer):
    """The size is that of the toned picture, so a crop in `picture_tones` changes it as the drawing does.

    >>> ImagePictureSizer.sizes.__name__
    'sizes'
    """

    def __init__(self, images: ImageSource) -> None:
        self._images = images

    def sizes(self, files: dict[str, str], tones: dict, project: VideoProject, file: str) -> dict[str, tuple[int, int]]:
        pictures = {va: self._images.load(project.images / name) for va, name in files.items()}
        for va in tones:
            if va not in pictures:
                raise VidkitError(f"picture_tones names {va!r}, which is not in `pictures`", file=file, fix="use a VA id of the `pictures` table")
        return {va: toned_picture(va, pic, tones, file).image.size for va, pic in pictures.items()}
