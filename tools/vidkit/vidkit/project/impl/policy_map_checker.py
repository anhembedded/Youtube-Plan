"""Checks a map against the policy of a niche pack."""
from __future__ import annotations

from collections.abc import Mapping

from vidkit.qa import Finding

from ..contracts.map_checker import MapChecker
from ..models.niche_pack import MapPolicy

__all__ = ["PolicyMapChecker"]


class PolicyMapChecker(MapChecker):
    """A layer is forbidden when its name is in the policy's list (compared without regard to case); a name is forbidden when it contains a forbidden name. Both are
    the niche's (AMN-8, D-022: no national borders and none of the islands Hoàng Sa and Trường Sa on its maps; AMN-13 has none of these since D-147), never the tool's.

    >>> PolicyMapChecker(MapPolicy(("country_borders",))).check({"layers": ["coast", "Country_Borders"]})[0].code
    'MAP-LAYER'
    """

    def __init__(self, policy: MapPolicy) -> None:
        self._layers = tuple(x.lower() for x in policy.forbidden_layers)
        self._names = tuple(x.lower() for x in policy.forbidden_names)
        self._allowed = {lang: tuple(x.lower() for x in layers) for lang, layers in policy.layers_allowed_in}

    def check(self, config: Mapping, scene: str | None = None, lang: str | None = None) -> list[Finding]:
        allowed = self._allowed.get(lang, ())
        found = [Finding("MAP-LAYER", f"the map draws the layer `{layer}`, which this niche forbids", scene) for layer in config.get("layers", []) if str(layer).lower() in self._layers and str(layer).lower() not in allowed]
        found += [Finding("MAP-NAME", f"the map shows `{name}`, which this niche forbids", scene) for name in config.get("names", [])
                  if any(bad in str(name).lower() for bad in self._names)]
        return found
