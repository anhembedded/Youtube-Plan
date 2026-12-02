"""StandardLightEffects: the catalogue of named light effects, with range checks that name the fix (VK-132)."""
from __future__ import annotations

import difflib

from vidkit.core import VidkitError

from ..contracts.light_effect import LightEffect, LightEffectCatalogue
from ..models.effect_spec import EffectSpec
from .light_effects import ChromaticOffset, FilmGrain, Glow, LightSweep, Vignette

__all__ = ["StandardLightEffects"]

# name -> (builder, {number: (default, low, high)}); the defaults are the tool's own, written here with their range
def _table() -> dict:
    """The effect table, built on demand so no module holds state."""
    return {
        "glow": (lambda g: Glow(g("radius"), g("strength"), g("threshold")), {"radius": (12.0, 1.0, 200.0), "strength": (0.5, 0.0, 1.0), "threshold": (170.0, 0.0, 255.0)}),
        "film-grain": (lambda g: FilmGrain(g("amount"), int(g("seed"))), {"amount": (0.08, 0.0, 1.0), "seed": (0.0, 0.0, 1e6)}),
        "vignette": (lambda g: Vignette(g("amount"), g("precision"), g("dither"), int(g("seed"))), {"amount": (0.4, 0.0, 1.0), "precision": (0.0, 0.0, 1.0), "dither": (0.0, 0.0, 2.0), "seed": (0.0, 0.0, 1e6)}),
        "light-sweep": (lambda g: LightSweep(g("width"), g("strength")), {"width": (0.25, 0.02, 1.0), "strength": (0.5, 0.0, 1.0)}),
        "chromatic-offset": (lambda g: ChromaticOffset(g("offset")), {"offset": (3.0, 0.0, 40.0)}),
    }


class StandardLightEffects(LightEffectCatalogue):
    """The five effects of D-199 section 3.5.

    >>> StandardLightEffects().make(EffectSpec("vignette")).describe()
    'vignette amount=0.4'
    """

    def names(self) -> tuple[str, ...]:
        return tuple(_table())

    def make(self, spec: EffectSpec, pointer: str = "") -> LightEffect:
        if spec.name not in _table():
            near = difflib.get_close_matches(spec.name, _table(), n=1)
            hint = f"did you mean `{near[0]}`? " if near else ""
            raise VidkitError(f"unknown effect {spec.name!r} at {pointer or 'effects'}", fix=f"{hint}use one of: {', '.join(_table())}")
        build, ranges = _table()[spec.name]
        given = dict(spec.values)
        for key, value in given.items():
            if key not in ranges:
                raise VidkitError(f"effect `{spec.name}` has no number `{key}` at {pointer}", fix=f"use only: {', '.join(ranges)}")
            lo, hi = ranges[key][1], ranges[key][2]
            if not lo <= value <= hi:
                raise VidkitError(f"effect `{spec.name}` {key}={value:g} is outside {lo:g}..{hi:g} at {pointer}", fix=f"write `{key}` between {lo:g} and {hi:g}")
        return build(lambda key: given.get(key, ranges[key][0]))
