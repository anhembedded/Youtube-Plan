"""VK-137: no dark gradient is drawn as visible steps (a switchable rule, D-076)."""
from __future__ import annotations

from vidkit.core import Ctx
from vidkit.scene import Scene

from ..contracts.checks import LintRule
from ..models.finding import Finding

__all__ = ["BandingRule", "longest_step"]

DARK = 80                # grey level (of 255) up to which a step is looked for: that is where one level is a visible band
ROWS = 24                # rows of a frame that are read


def longest_step(row: bytes, dark: int = DARK) -> tuple[int, int]:
    """`(longest step in pixels, grey levels in the staircase)` of one row. A staircase is at least four runs of one grey in a row, each one level above the one before (or each one below),
    all of them dark; its first and last runs are not counted because they are where the gradient starts and stops (a flat picture is not banding).

    >>> longest_step(bytes([10] * 50 + [11] * 40 + [12] * 30 + [13] * 20))
    (40, 4)
    """
    runs, i = [], 0
    while i < len(row):
        j = i
        while j < len(row) and row[j] == row[i]:
            j += 1
        runs.append((row[i], j - i))
        i = j
    best, k = (0, 0), 0
    while k < len(runs) - 1:
        e = k
        sign = runs[k + 1][0] - runs[k][0]
        while e + 1 < len(runs) and runs[e + 1][0] - runs[e][0] == sign and abs(sign) == 1 and runs[e + 1][0] <= dark:
            e += 1
        if e - k + 1 >= 4:
            best = max(best, (max(n for _, n in runs[k + 1:e]), e - k + 1))
        k = max(e, k + 1)
    return best


class BandingRule(LintRule):
    """Draws `probes` frames across the scene and reports the one whose longest one-level step in a dark gradient is longer than `max_step` pixels, with the
    number of grey levels in that staircase. `max_step` is written for a frame as wide as the theme's reference width and scales to the real one. The cure is a layer with `precision: "float"` (and `dither`), or a picture with more levels.

    >>> BandingRule(None, 24).code
    'LINT-BANDING'
    """

    def __init__(self, ctx: Ctx, max_step: int, probes: int = 6) -> None:
        if max_step < 2 or probes < 1:
            raise ValueError("max_step must be at least 2 and probes at least 1")
        self._ctx, self._max, self._probes = ctx, max_step, probes

    @property
    def code(self) -> str:
        return "LINT-BANDING"

    def check(self, scene: Scene) -> list[Finding]:
        total = scene.composition.frames / scene.composition.fps
        worst: tuple[int, int, float] | None = None
        for k in range(self._probes):
            t = total * (k + 0.5) / self._probes
            step, levels = self._frame(scene, t)
            if worst is None or step > worst[0]:
                worst = (step, levels, t)
        if worst is None or worst[0] <= self._max * scene.composition.width / self._ctx.theme.reference_width:
            return []
        return [Finding(self.code, f"a dark gradient shows steps {worst[0]} px long over {worst[1]} grey levels (the limit is {self._max} px of {self._ctx.theme.reference_width}): use `precision` float on the vignette or glow, or add `dither`", scene.name, worst[2], severity="warning")]

    def _frame(self, scene: Scene, t: float) -> tuple[int, int]:
        grey = scene.frame(t, self._ctx).convert("L")
        w, h = grey.size
        data = grey.tobytes()
        steps = [longest_step(data[y * w:(y + 1) * w]) for y in range(0, h, max(1, h // ROWS))]
        return max(steps, default=(0, 0))
