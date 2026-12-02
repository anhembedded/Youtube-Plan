"""The value that describes one adjustment layer (VK-129, D-199 section 3.2)."""
from __future__ import annotations

from dataclasses import dataclass

from vidkit.core import VidkitError

__all__ = ["AdjustSpec"]


@dataclass(frozen=True)
class AdjustSpec:
    """What an adjustment does to everything drawn below it: `brightness`, `contrast`, `saturation` (1.0 = unchanged), `blur` radius in pixels, a `tint` `(r, g, b)` mixed in by `tint_amount`, and an overall `strength` from 0 to 1.

    >>> AdjustSpec(brightness=0.8).is_identity
    False
    """
    brightness: float = 1.0
    contrast: float = 1.0
    saturation: float = 1.0
    blur: float = 0.0
    tint: tuple[int, int, int] = (0, 0, 0)
    tint_amount: float = 0.0
    strength: float = 1.0

    def __post_init__(self) -> None:
        low = min(self.brightness, self.contrast, self.saturation, self.blur)
        if low < 0 or not 0.0 <= self.tint_amount <= 1.0 or not 0.0 <= self.strength <= 1.0:
            raise VidkitError(f"adjust numbers are out of range: brightness {self.brightness}, contrast {self.contrast}, saturation {self.saturation}, blur {self.blur}, tint_amount {self.tint_amount}, strength {self.strength}",
                              fix="use brightness, contrast, saturation and blur of 0 or more, and tint_amount and strength between 0 and 1")

    @property
    def is_identity(self) -> bool:
        """True when applying the spec would change nothing."""
        return self.strength <= 0.0 or (self.brightness == 1.0 and self.contrast == 1.0 and self.saturation == 1.0 and self.blur <= 0.0 and self.tint_amount <= 0.0)

    def describe(self) -> str:
        """One line for `--info`: only the parameters that differ from the identity."""
        parts = [f"{k}={v}" for k, v in (("brightness", self.brightness), ("contrast", self.contrast), ("saturation", self.saturation), ("blur", self.blur), ("tint_amount", self.tint_amount), ("strength", self.strength)) if v != (0.0 if k in ("blur", "tint_amount") else 1.0)]
        return "adjust " + (" ".join(parts) or "identity")
