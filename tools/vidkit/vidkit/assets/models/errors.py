"""Errors of the assets module."""
from __future__ import annotations

from vidkit.core import VidkitError

__all__ = ["AssetError", "FontNotFound", "ImageTooLarge", "MattingUnavailable"]


class AssetError(VidkitError):
    """A file the build needs is missing or unusable.

    >>> str(AssetError("missing", file="a.png"))
    'missing (file: a.png)'
    """


class FontNotFound(AssetError):
    """No font file found in any searched place (VK-18).

    >>> issubclass(FontNotFound, AssetError)
    True
    """


class ImageTooLarge(AssetError):
    """An image file over the 50 MiB limit of D-028 (VK-19).

    >>> issubclass(ImageTooLarge, AssetError)
    True
    """


class MattingUnavailable(AssetError):
    """The optional packages or the model of the `[matting]` extra are not installed or cannot start (VK-93).

    >>> issubclass(MattingUnavailable, AssetError)
    True
    """
