"""Value object: how one kind of particle looks and moves (VK-133, D-199 section 3.6)."""
from __future__ import annotations

from dataclasses import dataclass

from vidkit.core import VidkitError

__all__ = ["ParticlePreset"]

SHAPES = ("dot", "streak")


@dataclass(frozen=True)
class ParticlePreset:
    """A particle kind: `size` in pixels at the reference width, velocity `(vx, vy)` in frame shares per second, `sway` (share), `colour`, `alpha` 0 to 1, a `shape`, `flicker` 0 to 1 and a default `count`.

    >>> ParticlePreset("snow", 6.0, 0.0, 0.08, 0.02, (255, 255, 255), 0.8, "dot", 0.0, 80).shape
    'dot'
    """
    name: str
    size: float
    vx: float
    vy: float
    sway: float
    colour: tuple[int, int, int]
    alpha: float
    shape: str
    flicker: float
    count: int

    def __post_init__(self) -> None:
        if self.size <= 0 or not 0.0 <= self.alpha <= 1.0 or not 0.0 <= self.flicker <= 1.0 or self.count < 0 or self.shape not in SHAPES:
            raise VidkitError(f"particle preset {self.name!r} is out of range (size>0, alpha and flicker 0..1, count>=0, shape one of {', '.join(SHAPES)})",
                              fix="correct the numbers of the preset in `pack.particle_presets`")
