"""Port: turn a scene written with `layers` into the same scene written with `shots` (D-205 section 3.3, VK-153)."""
from __future__ import annotations

from abc import ABC, abstractmethod

__all__ = ["SceneMigrator"]


class SceneMigrator(ABC):
    """Rewrite one raw scene as `shots`, only when the rewrite expands back to the same scene."""

    @abstractmethod
    def migrate(self, scene: dict, pack: dict, registry: dict) -> tuple[dict | None, str]:
        """Return `(scene with shots, "")` when the scene is recognised and its expansion equals the original, else `(None, reason)`.

        `pack` and `registry` are the raw `pack` and `registry` of the video (`registry.pictures` must hold the
        size of every picture the scene shows). Pre: `scene` has `layers` and no `shots`. Post: the input is not
        changed; the reason names the first layer, key or value that the intent layer cannot say.
        """
