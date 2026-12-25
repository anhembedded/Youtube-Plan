"""Named render profiles combining resolution, fps, preset and CRF (VK-PERF-02/03)."""
from __future__ import annotations

from vidkit.core import VidkitError

__all__ = ["list_render_profiles", "resolve_render_profile"]


def list_render_profiles() -> tuple[tuple[str, int, int, int, str, int], ...]:
    """Table-driven profiles: (name, width, height, fps, preset, crf).

    >>> len(list_render_profiles())
    4
    """
    base_w, base_h = 640, 360
    return (
        ("smoke360p5", base_w, base_h, 5, "veryfast", 27),
        ("preview480p10", 854, 480, 10, "veryfast", 25),
        ("pilot720p15", base_w * 2, base_h * 2, 15, "veryfast", 23),
        ("final1080p24", base_w * 3, base_h * 3, 24, "medium", 18),
    )


def resolve_render_profile(name: str) -> dict:
    """Resolve a named render profile into concrete output settings.

    >>> resolve_render_profile("smoke360p5")["size"]
    (640, 360)
    """
    for pname, width, height, fps, preset, crf in list_render_profiles():
        if pname == name:
            return {
                "profile": pname, "size": (width, height), "fps": fps,
                "preset": preset, "crf": crf,
            }
    names = ", ".join(row[0] for row in list_render_profiles())
    raise VidkitError(f"unknown render profile {name!r}", fix=f"use one of: {names}")
