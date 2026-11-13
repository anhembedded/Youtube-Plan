"""What every use case asks of its request before it builds a scene."""
from __future__ import annotations

from vidkit.core import VidkitError

__all__ = ["need_text"]


def need_text(text: str, name: str) -> None:
    """A source line is required: a picture without one cannot be credited (VK-16).

    >>> need_text("The Met", "source")
    """
    if not text.strip():
        raise VidkitError(f"the {name} of the scene is empty", fix=f"give the {name} of the picture")
