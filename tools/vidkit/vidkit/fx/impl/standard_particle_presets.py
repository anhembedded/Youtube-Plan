"""StandardParticlePresets: the four built-in presets, replaceable or extendable from the niche pack (VK-133)."""
from __future__ import annotations

import difflib
from collections.abc import Mapping

from vidkit.core import VidkitError

from ..contracts.particle_presets import ParticlePresetBook
from ..models.particle_preset import ParticlePreset

__all__ = ["StandardParticlePresets", "preset_from"]


def preset_from(name: str, values: Mapping[str, object]) -> ParticlePreset:
    """A preset from the numbers a pack gives; missing numbers come from a plain dust-like default.

    >>> preset_from("x", {"size": 4}).size
    4.0
    """
    return ParticlePreset(name, float(values.get("size", 4.0)), float(values.get("vx", 0.0)), float(values.get("vy", 0.0)), float(values.get("sway", 0.0)),
                          tuple(int(c) for c in values.get("colour", (255, 255, 255))), float(values.get("alpha", 0.6)), str(values.get("shape", "dot")),
                          float(values.get("flicker", 0.0)), int(values.get("count", 80)))


def _builtin() -> dict[str, ParticlePreset]:
    return {
        "dust": ParticlePreset("dust", 3.0, 0.004, -0.006, 0.01, (230, 220, 200), 0.45, "dot", 0.3, 120),
        "embers": ParticlePreset("embers", 4.0, 0.005, -0.12, 0.02, (255, 150, 60), 0.9, "dot", 0.6, 60),
        "snow": ParticlePreset("snow", 6.0, 0.0, 0.09, 0.02, (255, 255, 255), 0.8, "dot", 0.0, 100),
        "rain": ParticlePreset("rain", 2.0, -0.02, 0.9, 0.0, (190, 205, 225), 0.55, "streak", 0.0, 200),
    }


class StandardParticlePresets(ParticlePresetBook):
    """The built-ins plus any preset the pack defines (a pack preset of the same name wins).

    >>> StandardParticlePresets().get("snow").shape
    'dot'
    """

    def __init__(self, extra: Mapping[str, ParticlePreset] | None = None) -> None:
        self._table = {**_builtin(), **(extra or {})}

    def names(self) -> tuple[str, ...]:
        return tuple(self._table)

    def get(self, name: str, pointer: str = "") -> ParticlePreset:
        if name not in self._table:
            near = difflib.get_close_matches(name, self._table, n=1)
            hint = f"did you mean `{near[0]}`? " if near else ""
            raise VidkitError(f"unknown particle preset {name!r} at {pointer or 'particles'}", fix=f"{hint}use one of: {', '.join(self._table)} or define it in `pack.particle_presets`")
        return self._table[name]
