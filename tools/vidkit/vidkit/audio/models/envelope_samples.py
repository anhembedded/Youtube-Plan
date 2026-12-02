"""The loudness of a sound over time, one value per hop (VK-139)."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = ["EnvelopeSamples"]


@dataclass(frozen=True)
class EnvelopeSamples:
    """Loudness values from 0 (silent) to 1 (the loudest moment), one every `hop` seconds.

    >>> EnvelopeSamples(0.5, (0.0, 1.0)).at(0.25)
    0.5
    """
    hop: float
    values: tuple[float, ...]

    def __post_init__(self) -> None:
        if self.hop <= 0:
            raise ValueError("an envelope needs a hop above 0 seconds")

    def at(self, t: float) -> float:
        """The loudness at second `t`, linear between two hops; 0 outside the sound."""
        if not self.values or t < 0:
            return 0.0
        x = t / self.hop
        i = int(x)
        if i >= len(self.values) - 1:
            return self.values[-1] if i == len(self.values) - 1 else 0.0
        return self.values[i] + (self.values[i + 1] - self.values[i]) * (x - i)
