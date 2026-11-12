"""The error of the render module."""
from __future__ import annotations

from vidkit.core import VidkitError

__all__ = ["RenderError"]


class RenderError(VidkitError):
    """A scene that cannot be rendered the way it was asked (for example sent to worker processes).

    >>> str(RenderError("the scene cannot be sent to worker processes", scene="SC-1", fix="render with one worker"))
    'the scene cannot be sent to worker processes (scene: SC-1) - fix: render with one worker'
    """
