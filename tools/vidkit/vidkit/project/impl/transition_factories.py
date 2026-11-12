"""The factories that make the transitions between scenes from the scene file."""
from __future__ import annotations

from vidkit.core import DictRegistry, FrameBlender, Registry
from vidkit.fx import SoftOpen, Wipe
from vidkit.scene import Crossfade, Transition

from ..contracts.video_builder import TransitionFactory

__all__ = ["CrossfadeFactory", "SoftOpenFactory", "WipeFactory", "standard_transition_registry"]


class CrossfadeFactory(TransitionFactory):
    """FX-11.

    >>> CrossfadeFactory().make.__name__
    'make'
    """

    def make(self, spec: dict, blender: FrameBlender) -> Transition:
        return Crossfade(blender)


class SoftOpenFactory(TransitionFactory):
    """FX-12: `"floor": [r, g, b]` is the darkest colour the picture falls to.

    >>> SoftOpenFactory().make.__name__
    'make'
    """

    def make(self, spec: dict, blender: FrameBlender) -> Transition:
        return SoftOpen(blender, tuple(spec["floor"])) if "floor" in spec else SoftOpen(blender)


class WipeFactory(TransitionFactory):
    """FX-13.

    >>> WipeFactory().make.__name__
    'make'
    """

    def make(self, spec: dict, blender: FrameBlender) -> Transition:
        return Wipe(float(spec["softness"])) if "softness" in spec else Wipe()


def standard_transition_registry() -> Registry:
    """The transition factories by effect ID (FX-11 to FX-13).

    >>> standard_transition_registry().names()
    ['FX-11', 'FX-12', 'FX-13']
    """
    registry = DictRegistry()
    for fx_id, factory in (("FX-11", CrossfadeFactory), ("FX-12", SoftOpenFactory), ("FX-13", WipeFactory)):
        registry.register(fx_id, factory)
    return registry
