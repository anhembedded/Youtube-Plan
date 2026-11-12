"""The error of the scene module."""
from __future__ import annotations

from vidkit.core import VidkitError

__all__ = ["SceneError"]


class SceneError(VidkitError):
    """A scene, slot, join or schedule that cannot be built; names the scene and how to fix it.

    >>> str(SceneError("slots do not match scenes", scene="SC-1", fix="give one slot per scene"))
    'slots do not match scenes (scene: SC-1) - fix: give one slot per scene'
    """
