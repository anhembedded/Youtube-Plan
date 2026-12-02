"""VK-108: texts do not cover the main subject of a picture, as the scene file declares it (`subjects`)."""
from __future__ import annotations

from collections.abc import Mapping

from vidkit.core import Ctx
from vidkit.scene import LayerKind, Scene

from ..contracts.checks import LintRule
from ..models.finding import Finding
from .timeline import items

__all__ = ["SubjectRule"]


class SubjectRule(LintRule):
    """Every `step` seconds and at the moment each text appears, the ink of the text and source-line layers shown (the subtitle is left out: it has its own band, `LINT-OVERLAP`, and no `y` to move) must not overlap a region a picture layer of the same scene protects (the
    `subjects` boxes of the scene file, in the coordinates of the picture after `picture_tones` cropped it). A scene file with no `subjects` has no regions, so the rule finds nothing.
    `pointers` maps `id(layer)` to `"<file>#<pointer>"` of its entry in the scene file.

    >>> SubjectRule(None).code
    'LINT-SUBJECT'
    """

    def __init__(self, ctx: Ctx, pointers: Mapping[int, str] | None = None, step: float = 0.25) -> None:
        if step <= 0:
            raise ValueError("step must be above 0")
        self._ctx, self._pointers, self._step = ctx, pointers or {}, step

    @property
    def code(self) -> str:
        return "LINT-SUBJECT"

    def check(self, scene: Scene) -> list[Finding]:
        if self._ctx is None:
            return []
        total, size = scene.composition.frames / scene.composition.fps, scene.composition.size
        every = items(scene)
        texts = [i for i in every if (i.layer.kind in (LayerKind.TEXT, LayerKind.SOURCE_LINE) or getattr(i.layer, "fx_id", None) in ("FX-19", "FX-20")) and getattr(i.layer, "fx_id", None) != "FX-14"]
        pictures = [i for i in every if i.layer.kind == LayerKind.IMAGE]
        found, seen = [], set()
        moments = sorted({n * self._step for n in range(int(total / self._step) + 1)} | {i.start for i in texts if i.start < total})
        for t in moments:
            regions = [(p, r) for p in pictures if p.start <= t < p.end for r in p.layer.protected_regions(t - p.origin, size)]
            if not regions:
                continue
            for i in texts:
                ink = i.layer.bounds(t - i.origin, self._ctx, size) if i.start <= t < i.end else None
                hit = next((p for p, r in regions if ink is not None and p.scene == i.scene and ink.intersects(r)), None)
                if hit is not None and id(i.layer) not in seen:
                    seen.add(id(i.layer))
                    found.append(Finding(self.code, f"{i.layer.text!r} covers the main subject of the picture", i.scene, t, pointer=self._pointers.get(id(i.layer)),
                                         fix="move the text off the `subjects` box of the picture (change its `y` or `x`), or correct the box in `subjects`"))
        return found
