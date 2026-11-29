"""VK-08: texts do not cover each other or the subtitle band."""
from __future__ import annotations

from vidkit.core import Ctx, Rect
from vidkit.scene import LayerKind, Scene

from ..contracts.checks import LintRule
from ..models.finding import Finding
from .timeline import items

__all__ = ["TextOverlapRule"]

MAP_CHROME = ("title_cartouche", "compass_scale", "legend_box")    # fixed furniture of a motion map, as `bridge-manifest.json` names it (VK-97)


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

    @staticmethod
    def _map_rects(layer, local_t: float, ctx: Ctx, size: tuple[int, int]) -> list[tuple[str, Rect]]:
        cur = layer._pushed(local_t) if hasattr(layer, "_pushed") else layer
        if hasattr(cur, "text_rects"):
            return cur.text_rects(ctx, size)
        if hasattr(cur, "label_rects"):
            return [(f"label[{k}]", Rect(*r)) for k, r in enumerate(cur.label_rects(size, ctx))]
        return []

    def check(self, scene: Scene) -> list[Finding]:
        if self._ctx is None:
            return []
        total, size = scene.composition.frames / scene.composition.fps, scene.composition.size
        every = items(scene)
        texts = [i for i in every if i.layer.kind in (LayerKind.TEXT, LayerKind.SOURCE_LINE) or getattr(i.layer, "fx_id", None) in ("FX-19", "FX-20")]
        maps = [i for i in every if hasattr(i.layer, "text_rects") or hasattr(i.layer, "label_rects")]
        loupes = [i for i in every if getattr(i.layer, "fx_id", None) == "FX-05" and hasattr(i.layer, "bounds")]
        found, seen = [], set()
        moments = sorted({n * self._step for n in range(int(total / self._step) + 1)} | {i.start for i in texts if i.start < total})
        for t in moments:
            shown = [(i, i.layer.bounds(t - i.origin, self._ctx, size)) for i in texts if i.start <= t < i.end]
            shown = [(i, r) for i, r in shown if r is not None]
            self._check_texts(shown, t, found, seen)
            self._check_maps(maps, shown, t, size, found, seen)
            self._check_map_chrome(maps, t, size, found, seen)
            self._check_loupes(loupes, shown, t, size, found, seen)
        return found

    def _check_texts(self, shown, t: float, found: list[Finding], seen: set) -> None:
        for k, (a, ra) in enumerate(shown):
            if self._band is not None and ra.intersects(self._band) and ("band", id(a.layer)) not in seen:
                seen.add(("band", id(a.layer)))
                found.append(Finding(self.code, f"{a.layer.text!r} covers the subtitle band", a.scene, t))
            for b, rb in shown[k + 1:]:
                if a.scene == b.scene and ra.intersects(rb) and (id(a.layer), id(b.layer)) not in seen:
                    seen.add((id(a.layer), id(b.layer)))
                    found.append(Finding(self.code, f"{a.layer.text!r} and {b.layer.text!r} overlap", a.scene, t))

    def _check_maps(self, maps, shown, t: float, size: tuple[int, int], found: list[Finding], seen: set) -> None:
        for m in maps:
            if m.start <= t < m.end:
                is_fx17 = getattr(m.layer, "fx_id", None) == "FX-17"
                for label_name, mr in self._map_rects(m.layer, t - m.origin, self._ctx, size):
                    if is_fx17 and self._band is not None and mr.intersects(self._band) and ("map-band", id(m.layer), label_name) not in seen:
                        seen.add(("map-band", id(m.layer), label_name))
                        found.append(Finding(self.code, f"map label {label_name!r} covers the subtitle band", m.scene, t))
                    for i, tr in shown:
                        allow_fx14 = is_fx17 or getattr(i.layer, "fx_id", None) != "FX-14"
                        if i.scene == m.scene and allow_fx14 and mr.intersects(tr) and ("map", id(m.layer), label_name, id(i.layer)) not in seen:
                            seen.add(("map", id(m.layer), label_name, id(i.layer)))
                            found.append(Finding(self.code, f"map label {label_name!r} and {i.layer.text!r} overlap", i.scene, t))

    def _check_map_chrome(self, maps, t: float, size: tuple[int, int], found: list[Finding], seen: set) -> None:
        """A stop label of a motion map should not cover the map's own title, compass or legend. A warning, not an error: both boxes are estimates of the drawn ink
        (`motion_bridge`), so a person looks at the frame."""
        for m in maps:
            if not m.start <= t < m.end or getattr(m.layer, "fx_id", None) != "FX-17":
                continue
            rects = self._map_rects(m.layer, t - m.origin, self._ctx, size)
            chrome = [(name, r) for name, r in rects if name in MAP_CHROME]
            for stop, sr in (pair for pair in rects if pair[0].startswith("stop_")):
                for name, cr in chrome:
                    key = ("chrome", id(m.layer), stop, name)
                    if sr.intersects(cr) and key not in seen:
                        seen.add(key)
                        found.append(Finding(self.code, f"map label {stop!r} covers the map's {name}", m.scene, t, severity="warning"))

    def _check_loupes(self, loupes, shown, t: float, size: tuple[int, int], found: list[Finding], seen: set) -> None:
        for l in loupes:
            if l.start <= t < l.end:
                lr = l.layer.bounds(t - l.origin, self._ctx, size)
                if lr is not None:
                    for i, tr in shown:
                        if i.scene == l.scene and getattr(i.layer, "fx_id", None) != "FX-14" and lr.intersects(tr) and ("loupe", id(l.layer), id(i.layer)) not in seen:
                            seen.add(("loupe", id(l.layer), id(i.layer)))
                            found.append(Finding(self.code, f"loupe inset and {i.layer.text!r} overlap", i.scene, t))
