"""How a build draws and where it writes: one value for the quality choice and the draft scale (VK-94)."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = ["MotionSettings", "QUALITIES", "RenderProfile"]

QUALITIES = ("preview", "sample", "final")


@dataclass(frozen=True)
class RenderProfile:
    """`scale` or `short_side` shrinks the frame, `fps` lowers the project's rate (None: keep) and `suffix` marks every output file; only a profile without a suffix
    is a delivery that `build-manifest.json` may describe.

    >>> (RenderProfile("sample").delivers, RenderProfile("preview", short_side=480, fps=10, suffix="_preview").delivers)
    (True, False)
    """
    quality: str
    scale: float = 1.0
    short_side: int | None = None
    fps: int | None = None
    suffix: str = ""

    @property
    def delivers(self) -> bool:
        return self.suffix == ""


@dataclass(frozen=True)
class MotionSettings:
    """How motion clips are rendered: the Chromium GL backend (`auto` picks `angle` for a preview on Windows and macOS, else `null`, VK-96) and the size in GiB the motion
    cache is trimmed to after a build; sequences the build uses are always kept (VK-95). The default 20 GiB holds the 28 sequences of one 8 minute 1080p video of
    AMN-8 (about 18 GiB, measured 2026-11-29).

    >>> MotionSettings().gl
    'auto'
    """
    gl: str = "auto"
    cache_gb: float = 20.0
