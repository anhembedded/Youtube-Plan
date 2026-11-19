"""VK-08: texts do not cover each other or the subtitle band."""
from __future__ import annotations

from vidkit.core import Ctx, Rect
from vidkit.scene import LayerKind, Scene

from ..contracts.checks import LintRule
from ..models.finding import Finding
from .timeline import items

__all__ = ["TextOverlapRule"]


class TextOverlapRule(LintRule):
    """Every `step` seconds and at the moment each text appears (so a short text is never missed), texts of the same scene (the texts of two scenes meet only while a join dissolves one into the other), the ink of the text and source-line layers shown at that moment must not overlap each other, nor the `band` (the subtitle band
    in frame pixels, when the profile has one). Needs a `Ctx` because the ink depends on the font.

    >>> TextOverlapRule(None).code
    'LINT-OVERLAP'
    """

    def __init__(self, ctx: Ctx, step: float = 0.25, band: Rect | None = None) -> None:
        if step <= 0:
            raise ValueError("step must be above 0")
        self._ctx, self._step, self._band = ctx, step, band

    @property
    def code(self) -> str:
        return "LINT-OVERLAP"

    def check(self, scene: Scene) -> list[Finding]:
        total, size = scene.composition.frames / scene.composition.fps, scene.composition.size
        texts = [i for i in items(scene) if i.layer.kind in (LayerKind.TEXT, LayerKind.SOURCE_LINE)]
        found, seen = [], set()
        moments = sorted({n * self._step for n in range(int(total / self._step) + 1)} | {i.start for i in texts if i.start < total})
        for t in moments:
            shown = [(i, i.layer.bounds(t - i.origin, self._ctx, size)) for i in texts if i.start <= t < i.end]
            shown = [(i, r) for i, r in shown if r is not None]
            for k, (a, ra) in enumerate(shown):
                if self._band is not None and ra.intersects(self._band) and ("band", id(a.layer)) not in seen:
                    seen.add(("band", id(a.layer)))
                    found.append(Finding(self.code, f"{a.layer.text!r} covers the subtitle band", a.scene, t))
                for b, rb in shown[k + 1:]:
                    if a.scene == b.scene and ra.intersects(rb) and (id(a.layer), id(b.layer)) not in seen:      # texts of two scenes meet only in a join, where they dissolve
                        seen.add((id(a.layer), id(b.layer)))
                        found.append(Finding(self.code, f"{a.layer.text!r} and {b.layer.text!r} overlap", a.scene, t))
        return found
