"""Dims or night-tones a picture and covers parts of it as the `picture_tones` of a scene file says (VK-72)."""
from __future__ import annotations

from vidkit.core import Picture, VidkitError
from vidkit.fx import ChartTone

__all__ = ["picture_tone", "tone_error", "toned_picture"]


def toned_picture(va: str, picture: Picture, tones: dict, file: str) -> Picture:
    """The picture, dimmed or night-toned and cropped or covered when `tones[va]` (`mode`, `dim`, `crop`, `cover`) exists; never changed otherwise.

    >>> toned_picture.__name__
    'toned_picture'
    """
    tone = picture_tone(va, tones, file)
    try:
        return picture if tone is None else tone.apply(picture)
    except VidkitError as e:
        raise tone_error(va, file, e) from e


def picture_tone(va: str, tones: dict, file: str) -> ChartTone | None:
    if va not in tones:
        return None
    t = tones[va]
    if not isinstance(t, dict):
        raise VidkitError(f"picture_tones[{va!r}] is not an object", file=file, fix='write {"mode": "night"} or another tone object')
    try:
        return ChartTone(str(t.get("mode", "night")), float(t.get("dim", 0.5)), t.get("crop"), t.get("cover", ()))
    except (VidkitError, TypeError, ValueError) as e:
        raise tone_error(va, file, e) from e


def tone_error(va: str, file: str, error: Exception) -> VidkitError:
    return VidkitError(f"picture_tones[{va!r}]: {error}", file=file, fix="check the picture_tones entry: mode night|dim|none, dim 0 to 1, crop and cover as fractions")
