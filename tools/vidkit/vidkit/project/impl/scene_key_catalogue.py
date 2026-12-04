"""The keys one layer of an effect may have, read from the key catalogue of the scene file (VK-98) for the timeline parser."""
from __future__ import annotations

from collections.abc import Mapping

from vidkit.timeline import KeyCatalogue

from ..models import scene_keys
from .fx_names import canonical_fx

__all__ = ["SceneKeyCatalogue"]


class SceneKeyCatalogue(KeyCatalogue):
    """An effect that is not in the catalogue has no unknown keys, so a new effect is not refused before its keys are written.

    >>> SceneKeyCatalogue().unknown("FX-03", {"fx": "FX-03", "camera": "main", "bogus": 1})
    ('bogus',)
    """

    def unknown(self, fx: str, layer: Mapping) -> tuple[str, ...]:
        code = canonical_fx(fx)
        known = scene_keys.fx_keys(code)
        if not known:
            return ()
        allowed = {k.name for k in scene_keys.COMMON_LAYER_KEYS + known}
        return tuple(k for k in layer if k not in allowed)
