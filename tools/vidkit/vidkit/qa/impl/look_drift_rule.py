"""Lint rule `LINT-LOOK-DRIFT`: flags scenes whose sampled warmth drifts from the niche look target (VK-116)."""
from __future__ import annotations

from vidkit.core import Ctx, VidkitError
from vidkit.scene import Scene

from ..contracts.checks import LintRule
from ..models.finding import Finding

__all__ = ["LookDriftRule"]


class LookDriftRule(LintRule):
    """Checks sampled `Scene.frame(t, ctx)` warmth `(R - B)` against `target_warmth` (0 cost when disabled).

    >>> LookDriftRule().code
    'LINT-LOOK-DRIFT'
    """

    def __init__(self, target_warmth: float | None = None, max_drift: float = 25.0, ctx: Ctx | None = None) -> None:
        self._target, self._max_drift, self._ctx = target_warmth, max_drift, ctx

    @property
    def code(self) -> str:
        return "LINT-LOOK-DRIFT"

    def check(self, scene: Scene) -> list[Finding]:
        """Return a warning `Finding` if sampled scene warmth drifts beyond `max_drift`."""
        if self._target is None or self._ctx is None or scene.composition.seconds <= 0:
            return []
        t = scene.composition.seconds * 0.5
        img = scene.frame(t, self._ctx).convert("RGB").resize((32, 18))
        pixels = list(img.get_flattened_data())
        warmth = sum(r - b for r, _g, b in pixels) / max(1, len(pixels))
        drift = abs(warmth - self._target)
        if drift > self._max_drift:
            return [Finding(
                self.code,
                f"scene warmth {warmth:.1f} drifts {drift:.1f} from niche target {self._target:.1f}",
                scene.name,
                round(t, 2),
                severity="warning",
                fix="adjust `look` or `picture_tones` to match the niche look profile",
            )]
        return []
