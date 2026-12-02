"""Value object: one named light effect with its numbers (VK-132, D-199 section 3.5)."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = ["EffectSpec"]


@dataclass(frozen=True)
class EffectSpec:
    """The name of an effect (`glow`, `film-grain`, ...) and the numbers the scene file gave it, as sorted `(key, value)` pairs.

    >>> EffectSpec("glow", (("radius", 8.0),)).get("radius", 1.0)
    8.0
    """
    name: str
    values: tuple[tuple[str, float], ...] = ()

    def get(self, key: str, default: float) -> float:
        """The number given for `key`, or `default`."""
        return dict(self.values).get(key, default)
