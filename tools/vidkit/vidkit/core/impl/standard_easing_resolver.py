"""StandardEasingResolver: the names of the catalogue plus the niche pack's own names (VK-130)."""
from __future__ import annotations

import difflib
import re

from ..contracts.easing import Easing
from ..contracts.easing_resolver import EasingResolver
from ..models.errors import VidkitError
from .easings import LinearEasing, SmoothStep, SpringEasing
from .named_easings import BackEasing, BounceEasing, CubicBezierEasing, ElasticEasing, ExpoEasing, HoldEasing, PowerEasing

__all__ = ["StandardEasingResolver"]

_BEZIER_PATTERN = r"^bezier\(\s*([-\d.]+)\s*,\s*([-\d.]+)\s*,\s*([-\d.]+)\s*,\s*([-\d.]+)\s*\)$"


def _catalogue() -> dict[str, Easing]:
    out: dict[str, Easing] = {"linear": LinearEasing(), "smooth": SmoothStep(), "spring": SpringEasing(), "hold": HoldEasing()}
    for mode in ("in", "out", "in_out"):
        for name, power in (("quad", 2), ("cubic", 3), ("quart", 4), ("quint", 5)):
            out[f"{mode}_{name}"] = PowerEasing(power, mode)
        out[f"{mode}_expo"], out[f"{mode}_back"] = ExpoEasing(mode), BackEasing(mode)
        out[f"{mode}_elastic"], out[f"{mode}_bounce"] = ElasticEasing(mode), BounceEasing(mode)
    return out


class StandardEasingResolver(EasingResolver):
    """Resolves a catalogue name, `bezier(x1,y1,x2,y2)` or an alias (a name the pack maps to either of those).

    >>> StandardEasingResolver().resolve("in_cubic").value(0.5)
    0.125
    >>> StandardEasingResolver({"settle": "out_back"}).resolve("settle").value(1.0)
    1.0
    """

    def __init__(self, aliases: dict[str, str] | None = None) -> None:
        self._table, self._aliases = _catalogue(), dict(aliases or {})

    def names(self) -> tuple[str, ...]:
        return tuple(sorted(set(self._table) | set(self._aliases)))

    def resolve(self, name: str, pointer: str = "") -> Easing:
        text = self._aliases.get(name, name)
        if text in self._table:
            return self._table[text]
        m = re.match(_BEZIER_PATTERN, text.replace(" ", ""))
        if m:
            try:
                return CubicBezierEasing(*(float(g) for g in m.groups()))
            except ValueError as err:
                raise VidkitError(f"{err} (at {pointer or 'easing'})", fix="write bezier(x1,y1,x2,y2) with x1 and x2 between 0 and 1, for example bezier(0.25,0.1,0.25,1)") from None
        near = difflib.get_close_matches(name, self.names(), n=1, cutoff=0.5)
        hint = f"did you mean `{near[0]}`?" if near else f"use one of: {', '.join(self.names())}"
        raise VidkitError(f"unknown easing {name!r} (at {pointer or 'easing'})", fix=f"{hint} or write bezier(x1,y1,x2,y2)")
