"""Camera clock, zoom caps, easing, and clamping helpers for cinematic full-bleed."""
from __future__ import annotations

import math

from vidkit.core import VidkitError

__all__ = ["ZOOM_CAPS", "camera_ease", "clamp_with_note", "validate_easing", "zoom_cap", "zoom_range"]

ZOOM_CAPS = (
    ("establishing-push", 1.06), ("profile-drift", 1.06), ("pan", 1.06),
    ("memory-pull", 1.06), ("pull-back", 1.06), ("quiet-hold", 1.04),
    ("ending-hold", 1.05), ("macro-push", 1.12),
)


def zoom_cap(move: str) -> float:
    """The highest zoom a camera move may use in the cinematic layer.

    >>> zoom_cap("profile-drift"), zoom_cap("macro-push"), zoom_cap("unknown")
    (1.06, 1.12, 1.06)
    """
    return dict(ZOOM_CAPS).get(move, 1.06)


def zoom_range(move: str, zoom_from: float, zoom_to: float) -> tuple[float, float]:
    """Clamp ``(zoom_from, zoom_to)`` to ``[1.0, zoom_cap(move)]``.

    >>> zoom_range("memory-pull", 1.13, 1.05)
    (1.06, 1.05)
    """
    cap = zoom_cap(move)
    return (max(1.0, min(cap, float(zoom_from))), max(1.0, min(cap, float(zoom_to))))


def camera_ease(u: float) -> float:
    """Ease that keeps 65% velocity at both clip joins (``easing="through"``).

    >>> round(camera_ease(0.0), 3), round(camera_ease(0.5), 3), round(camera_ease(1.0), 3)
    (0.0, 0.5, 1.0)
    """
    u = max(0.0, min(1.0, u))
    return u - 0.35 * math.sin(2.0 * math.pi * u) / (2.0 * math.pi)


def validate_easing(easing: str) -> str:
    """Ensure ``easing`` is one of ``smooth``, ``linear``, or ``through``."""
    if easing not in ("smooth", "linear", "through"):
        raise VidkitError(f"unknown cinematic camera easing {easing!r}",
                          fix='use "smooth", "linear" or "through"')
    return easing


def clamp_with_note(label: str, value: float, low: float, high: float, notes: list[str]) -> float:
    """Clamp ``value`` into ``[low, high]`` and append an explicit warning note if changed."""
    raw = float(value)
    clamped = max(low, min(high, raw))
    if clamped != raw:
        notes.append(f"{label} {raw:g} clamped to {clamped:g}")
    return clamped
