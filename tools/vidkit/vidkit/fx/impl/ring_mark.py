"""The ring mark of FX-24: an ellipse drawn round a spot, with an echo that spreads from it (VK-81)."""
from __future__ import annotations

from PIL import ImageDraw

from vidkit.core import Colour, Rect

from .drawing import ease

__all__ = ["draw_ring"]

ECHO_SECONDS = 1.4      # one echo ring spreads and fades in this long, then the next starts


def draw_ring(d: ImageDraw.ImageDraw, r: Rect, since: float, grow: float, a: float, k: float, colour: Colour) -> None:
    """Draws on `d` the ellipse inscribed in `r`, `since` seconds after its mark started: it grows from 60 % of its size over `grow` seconds, and from then on an echo ring spreads
    from it every 1.4 s, fading as it goes. `a` is the visibility 0..1 and `k` the frame scale.

    >>> from PIL import Image
    >>> draw_ring(ImageDraw.Draw(Image.new("RGBA", (40, 40))), Rect(10, 10, 30, 30), 0.5, 0.2, 1.0, 1.0, (255, 0, 0))
    """
    u = 1.0 if grow <= 0 else ease(since / grow)
    cx, cy, hw, hh = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2, (r.x1 - r.x0) / 2, (r.y1 - r.y0) / 2
    s = 0.6 + 0.4 * u
    width = max(2, round(4 * k))
    d.ellipse((cx - hw * s, cy - hh * s, cx + hw * s, cy + hh * s), outline=colour + (round(235 * a * u),), width=width)
    if since >= grow:
        phase = ((since - grow) / ECHO_SECONDS) % 1.0
        e = 1.0 + 0.7 * phase
        d.ellipse((cx - hw * e, cy - hh * e, cx + hw * e, cy + hh * e), outline=colour + (round(150 * a * (1 - phase)),), width=max(1, round(3 * k)))
