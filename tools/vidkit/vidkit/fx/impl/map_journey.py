"""FX-08: a route drawn across a map."""
from __future__ import annotations

from collections.abc import Sequence
import math

from PIL import Image, ImageDraw, ImageFilter

from vidkit.core import Camera, Canvas, Ctx, ImagePatch, Span
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from .drawing import check_positive, fade

__all__ = ["MapJourney"]


class MapJourney(Overlay):
    """A glowing route through `points` (picture pixels of the map), drawn from the first point to the last over `draw_seconds`, with a dot at each stop
    that pulses when the route reaches it. The route follows the shared camera. What a map may or may not show (borders, names) is not decided here.

    >>> MapJourney(None, [(0, 0), (10, 10)], (0.0, 3.0)).fx_id
    'FX-08'
    """
    fx_id, title = "FX-08", "Map journey"
    kind, source, text = LayerKind.OVERLAY, "", ""

    def __init__(self, camera: Camera, points: Sequence[tuple[float, float]], span: Span | tuple[float, float], draw_seconds: float = 2.0, edge: float = 0.4, curve: bool = True) -> None:
        if len(points) < 2:
            raise ValueError("a journey needs at least two points")
        check_positive(draw_seconds, "draw_seconds", "FX-08")
        self._camera, self._points, self._span, self._draw, self._edge, self._curve = camera, tuple(points), Span.from_value(span), draw_seconds, edge, curve
        self._steps = 12 if curve else 1

    @property
    def moving(self) -> bool:
        return True

    @property
    def span(self) -> Span:
        return self._span

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    @staticmethod
    def _smooth(pts: list[tuple[float, float]], steps: int) -> list[tuple[float, float]]:
        """A smooth curve through the points (Catmull-Rom), `steps` pieces between neighbours; the original points stay on it."""
        padded = [pts[0], *pts, pts[-1]]
        out = [pts[0]]
        for i in range(1, len(padded) - 2):
            p0, p1, p2, p3 = padded[i - 1], padded[i], padded[i + 1], padded[i + 2]
            for s in range(1, steps + 1):
                u = s / steps
                out.append(tuple(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * u + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * u * u
                                       + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * u ** 3) for j in range(2)))
        return out

    def _route(self, t: float) -> tuple[list[tuple[float, float]], int]:
        """The frame-space polyline reached at `t` and how many stops it has reached."""
        to_frame = self._camera.transform_at(t)
        pts = [to_frame.apply_point(*p) for p in (self._smooth(list(self._points), self._steps) if self._curve else self._points)]
        lengths = [((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5 for a, b in zip(pts, pts[1:])]
        done_drawing = t - self._span[0] >= self._draw
        reach = sum(lengths) if done_drawing else max(0.0, (t - self._span[0]) / self._draw) * sum(lengths)
        out, done = [pts[0]], 1
        for (a, b), n in zip(zip(pts, pts[1:]), lengths):
            if reach >= n - 1e-9:                     # a float left over from earlier segments must not hide the last stop
                out.append(b)
                reach, done = max(0.0, reach - n), done + 1
            else:
                u = reach / n if n else 0
                out.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u))
                break
        return out, (done - 1) // self._steps + 1

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a <= 0:
            return
        w, h = canvas.size
        k = w / ctx.theme.reference_width
        route, stops = self._route(t)
        to_frame = self._camera.transform_at(t)
        blur_r = 8 * k
        gw = max(4, round(16 * k))
        pad = math.ceil(blur_r * 4) + gw + 4
        xs = [p[0] for p in route]
        ys = [p[1] for p in route]
        px0, py0 = max(0, math.floor(min(xs)) - pad), max(0, math.floor(min(ys)) - pad)
        px1, py1 = min(w, math.ceil(max(xs)) + pad), min(h, math.ceil(max(ys)) + pad)
        if px1 > px0 and py1 > py0:
            glow = Image.new("RGBA", (px1 - px0, py1 - py0), (0, 0, 0, 0))
            shifted = [(x - px0, y - py0) for x, y in route]
            ImageDraw.Draw(glow).line(shifted, fill=ctx.theme.accent + (round(230 * a),), width=gw, joint="curve")
            canvas.composite(ImagePatch(glow.filter(ImageFilter.GaussianBlur(blur_r)), (px0, py0), False, None, (w, h)))
        line = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        draw = ImageDraw.Draw(line)
        draw.line(route, fill=(255, 255, 255, round(255 * a)), width=max(2, round(5 * k)), joint="curve")
        for i, p in enumerate(self._points[:stops]):
            x, y = to_frame.apply_point(*p)
            r = max(4, round((12 + (6 if i == stops - 1 else 0)) * k))
            draw.ellipse((x - r, y - r, x + r, y + r), fill=ctx.theme.accent + (round(255 * a),), outline=(255, 255, 255, round(255 * a)), width=max(1, round(3 * k)))
        canvas.composite(line)
