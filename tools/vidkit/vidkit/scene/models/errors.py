"""The error of the scene module."""
from __future__ import annotations

from vidkit.core import VidkitError

__all__ = ["SceneError", "UnfingerprintableError"]


class SceneError(VidkitError):
    """A scene, slot, join or schedule that cannot be built; names the scene and how to fix it.

    >>> str(SceneError("slots do not match scenes", scene="SC-1", fix="give one slot per scene"))
    'slots do not match scenes (scene: SC-1) - fix: give one slot per scene'
    """


class UnfingerprintableError(SceneError):
    """A scene holds something whose content cannot be read (a function, an open handle): its segment is not cached.

    >>> str(UnfingerprintableError("scene.layers[0] holds a function", scene="SC-1", fix="use a layer class, not a lambda"))
    'scene.layers[0] holds a function (scene: SC-1) - fix: use a layer class, not a lambda'
    """
