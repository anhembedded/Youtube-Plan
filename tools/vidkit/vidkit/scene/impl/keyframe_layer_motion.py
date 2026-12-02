"""Keyframe and named preset motion evaluator for any Layer (VK-114)."""
from __future__ import annotations

import math

from vidkit.core import Easing, Span, VidkitError

from ..contracts.layer_motion import LayerMotion

__all__ = ["KeyframeLayerMotion", "named_motion_keys"]


def _clamp01(v: float) -> float:
    return max(0.0, min(1.0, v))


def _ease_out(u: float) -> float:
    u = _clamp01(u)
    return 1.0 - (1.0 - u) ** 3


def _preset_states(enter: str | None, exit_name: str | None, emphasis: str | None) -> tuple[list[float], list[float], list[float]]:
    start_s = [0.0, 0.0, 1.0, 1.0, 0.0]
    mid_s = [0.0, 0.0, 1.0, 1.0, 0.0]
    end_s = [0.0, 0.0, 1.0, 1.0, 0.0]
    enter_map = {"rise": [0.0, 40.0, 1.0, 0.0, 0.0], "fade": [0.0, 0.0, 1.0, 0.0, 0.0], "pop": [0.0, 0.0, 0.85, 0.0, 0.0], "slide_left": [80.0, 0.0, 1.0, 0.0, 0.0], "slide_right": [-80.0, 0.0, 1.0, 0.0, 0.0]}
    if enter is not None:
        if enter not in enter_map:
            raise VidkitError(f"unknown enter preset {enter!r}", fix="use rise, fade, pop, slide_left, or slide_right")
        start_s = enter_map[enter]
    if exit_name == "fade":
        end_s[3] = 0.0
    elif exit_name == "sink":
        end_s[1], end_s[3] = 40.0, 0.0
    elif exit_name is not None:
        raise VidkitError(f"unknown exit preset {exit_name!r}", fix="use fade or sink")
    if emphasis == "pulse":
        mid_s[2] = 1.06
    elif emphasis is not None:
        raise VidkitError(f"unknown emphasis preset {emphasis!r}", fix="use pulse")
    return start_s, mid_s, end_s


def named_motion_keys(enter: str | None = None, exit_name: str | None = None,
                      emphasis: str | None = None, span: Span = Span(0.0, 2.0),
                      dur_s: float = 0.4) -> tuple[tuple[float, float, float, float, float, float], ...]:
    """Build `(t, dx, dy, scale, opacity, rotate)` keyframes from named presets.

    >>> keys = named_motion_keys(enter="rise", span=Span(0.0, 2.0))
    >>> (keys[0][2], keys[1][2], keys[0][4], keys[1][4])
    (40.0, 0.0, 0.0, 1.0)
    """
    s, e = span.start, span.end
    d = min(dur_s, max(0.05, (e - s) * 0.4))
    start_state, mid_state, end_state = _preset_states(enter, exit_name, emphasis)
    keys = [(s, *start_state), (s + d, 0.0, 0.0, 1.0, 1.0, 0.0)]
    if emphasis:
        keys.append(((s + e) / 2.0, *mid_state))
    if exit_name:
        keys.append((max(s + d, e - d), 0.0, 0.0, 1.0, 1.0, 0.0))
    keys.append((e, *end_state))
    return tuple(keys)


class KeyframeLayerMotion(LayerMotion):
    """Interpolates `(dx, dy, scale, opacity, rotate_deg)` across sorted keyframes.

    >>> km = KeyframeLayerMotion(((0.0, 0.0, 40.0, 1.0, 0.0, 0.0), (1.0, 0.0, 0.0, 1.0, 1.0, 0.0)))
    >>> km.sample(1.0, Span(0.0, 2.0))
    (0.0, 0.0, 1.0, 1.0, 0.0)
    """

    def __init__(self, keys: tuple[tuple[float, float, float, float, float, float], ...], eases: tuple[Easing | None, ...] | None = None) -> None:
        if not keys:
            raise VidkitError("KeyframeLayerMotion needs at least one keyframe", fix="provide at least one keyframe")
        order = sorted(range(len(keys)), key=lambda i: keys[i][0])
        self._keys = tuple(keys[i] for i in order)
        self._eases = tuple((eases[i] if eases is not None and i < len(eases) else None) for i in order)

    @property
    def eases(self) -> tuple[Easing | None, ...]:
        """The curve of the segment that starts at each keyframe (`None` = the default ease-out), VK-130."""
        return self._eases

    def sample(self, t: float, span: Span) -> tuple[float, float, float, float, float]:
        """Return `(dx, dy, scale, opacity, rotate_deg)` at `t`."""
        if t <= self._keys[0][0]:
            return self._keys[0][1:]
        if t >= self._keys[-1][0]:
            return self._keys[-1][1:]
        for i in range(len(self._keys) - 1):
            a, b = self._keys[i], self._keys[i + 1]
            if a[0] <= t <= b[0]:
                u = 0.0 if math.isclose(a[0], b[0]) else self._curve(i, (t - a[0]) / (b[0] - a[0]))
                return tuple(a[j] + (b[j] - a[j]) * u for j in range(1, 6))  # type: ignore[return-value]
        return self._keys[-1][1:]

    def _curve(self, i: int, progress: float) -> float:
        """Progress 0..1 through segment `i`, shaped by its easing or by the default ease-out."""
        ease = self._eases[i]
        return _ease_out(progress) if ease is None else ease.value(progress)
