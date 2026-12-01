"""VK-108: texts stay out of the part of the frame a platform's own buttons and captions cover."""
from __future__ import annotations

from collections.abc import Mapping

from vidkit.core import Ctx, Rect
from vidkit.scene import LayerKind, Scene

from ..contracts.checks import LintRule
from ..models.finding import Finding
from .timeline import items

__all__ = ["SAFE_AREA_SIDES", "SafeAreaRule"]

SAFE_AREA_SIDES = ("top", "bottom", "left", "right")


class SafeAreaRule(LintRule):
    """The ink of a text or source-line layer must not reach into the strips of the frame that the niche pack lists in `lint.safe_area` (`top`, `bottom`, `left`, `right`, in pixels of the
    reference frame of the `Theme`; scaled to the frame being checked). Subtitles are left out: they have their own band (`LINT-OVERLAP`). This is the platform's area, not the `safe_left` and
    `safe_right` margins of the `Theme`, which are where the tool puts text. There is no default: the pack says what it measured.

    >>> SafeAreaRule(None, {"top": 100}).code
    'LINT-SAFE-AREA'
    """

    def __init__(self, ctx: Ctx, area: Mapping[str, float], pointers: Mapping[int, str] | None = None, step: float = 0.25) -> None:
        if step <= 0:
            raise ValueError("step must be above 0")
        unknown = set(area) - set(SAFE_AREA_SIDES)
        if unknown or any(v < 0 for v in area.values()):
            raise ValueError(f"safe_area takes {', '.join(SAFE_AREA_SIDES)} as numbers of 0 or more")
        self._ctx, self._area, self._pointers, self._step = ctx, dict(area), pointers or {}, step

    @property
    def code(self) -> str:
        return "LINT-SAFE-AREA"

    def _strips(self, size: tuple[int, int]) -> list[tuple[str, Rect]]:
        w, h = size
        k = w / self._ctx.theme.reference_width
        a = {side: self._area.get(side, 0) * k for side in SAFE_AREA_SIDES}
        strips = [("top", Rect(0, 0, w, a["top"])), ("bottom", Rect(0, h - a["bottom"], w, h)), ("left", Rect(0, 0, a["left"], h)), ("right", Rect(w - a["right"], 0, w, h))]
        return [(side, r) for side, r in strips if r.x1 > r.x0 and r.y1 > r.y0]

    def check(self, scene: Scene) -> list[Finding]:
        if self._ctx is None or not self._area:
            return []
        total, size = scene.composition.frames / scene.composition.fps, scene.composition.size
        texts = [i for i in items(scene) if (i.layer.kind in (LayerKind.TEXT, LayerKind.SOURCE_LINE) or getattr(i.layer, "fx_id", None) in ("FX-19", "FX-20")) and getattr(i.layer, "fx_id", None) != "FX-14"]
        strips, found, seen = self._strips(size), [], set()
        moments = sorted({n * self._step for n in range(int(total / self._step) + 1)} | {i.start for i in texts if i.start < total})
        for t in moments:
            for i in texts:
                ink = i.layer.bounds(t - i.origin, self._ctx, size) if i.start <= t < i.end else None
                side = next((name for name, r in strips if ink is not None and ink.intersects(r)), None)
                if side is not None and id(i.layer) not in seen:
                    seen.add(id(i.layer))
                    found.append(Finding(self.code, f"{i.layer.text!r} reaches into the {side} strip the platform covers", i.scene, t, pointer=self._pointers.get(id(i.layer)),
                                         fix=f"move the text inside the safe area (the `{side}` of `lint.safe_area` is {self._area.get(side, 0):g} px of the reference frame)"))
        return found
