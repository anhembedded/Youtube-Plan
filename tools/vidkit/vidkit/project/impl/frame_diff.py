"""Pillow measure of the difference between two frames (D-191 3.4, VK-109)."""
from __future__ import annotations

from PIL import Image, ImageChops, ImageStat

from ..contracts.frame_diff import FrameDiff

__all__ = ["PillowFrameDiff"]


class PillowFrameDiff(FrameDiff):
    """Both frames are drawn by the same tool on the same machine and never compressed, so a frame that did not change gives exactly 0 and a threshold of 0 is right.

    >>> PillowFrameDiff().measure(Image.new("RGB", (2, 2)), Image.new("RGB", (2, 2)))
    (0.0, 0.0)
    """

    def measure(self, a: Image.Image, b: Image.Image) -> tuple[float, float]:
        a, b = a.convert("RGB"), b.convert("RGB")
        if a.size != b.size:
            raise ValueError(f"frames of {a.size} and {b.size} cannot be compared")
        diff = ImageChops.difference(a, b)
        mean = sum(ImageStat.Stat(diff).mean) / 3
        r, g, bl = diff.split()
        any_channel = ImageChops.lighter(ImageChops.lighter(r, g), bl)
        total = a.width * a.height
        return mean, (total - any_channel.histogram()[0]) / total if total else 0.0
