"""FX-18: ships and shots that move along their tracks on a chart."""
from __future__ import annotations

from collections.abc import Sequence

from PIL import Image, ImageDraw

from vidkit.core import Camera, Canvas, Colour, Ctx, Span
from vidkit.scene import LayerKind

from ..contracts.overlay import Overlay
from ..models.track import Track
from .drawing import fade
from .polyline import cut

__all__ = ["TrackAnimation"]

SUPER = 2           # lines are drawn this many times larger and reduced, so a thin line has a soft edge


class TrackAnimation(Overlay):
    """Draws each `Track` over the picture seen through the shared `camera`: a `trail` grows from its first to its last point between `start` and `until` behind a dot and stays;
    a `shot` is a short bright piece that runs along the points and fades out `linger` seconds after `until`. The animation is only a drawing over the chart: it adds no
    data to it, and the factory snaps hand-read points onto the printed lines when the entry asks for it.

    >>> TrackAnimation(None, [Track(((0, 0), (10, 10)), 0.0, 2.0)], (0.0, 3.0)).fx_id
    'FX-18'
    """
    fx_id, title = "FX-18", "Moving tracks"
    kind, source, text = LayerKind.OVERLAY, "", ""

    def __init__(self, camera: Camera, tracks: Sequence[Track], span: Span | tuple[float, float], edge: float = 0.4) -> None:
        self._camera, self._tracks, self._span, self._edge = camera, tuple(tracks), Span.from_value(span), edge

    @property
    def moving(self) -> bool:
        return True

    @property
    def span(self) -> Span:
        return self._span

    def amount(self, t: float) -> float:
        return fade(t, self._span[0], self._span[1], self._edge)

    @staticmethod
    def _share(track: Track, t: float) -> float:
        """How far along its points the track has got at `t`, 0 to 1."""
        return max(0.0, min(1.0, (t - track.start) / (track.until - track.start)))

    @staticmethod
    def _visible(track: Track, t: float) -> float:
        """1 while a track is shown; a shot fades over its `linger` seconds after it arrives."""
        if track.kind == "trail" or t <= track.until:
            return 1.0
        return max(0.0, 1.0 - (t - track.until) / track.linger) if track.linger else 0.0

    def _piece(self, track: Track, to_frame, t: float, accent: Colour, amount: float) -> tuple[list, tuple] | None:
        """The frame-pixel polyline a track shows at `t` and its colour with alpha, or None when nothing of it shows."""
        seen = self._visible(track, t) * amount
        if t < track.start or seen <= 0:
            return None
        share = self._share(track, t)
        piece = cut([to_frame.apply_point(*p) for p in track.points], 0.0 if track.kind == "trail" else max(0.0, share - track.tail), share)
        return (piece, (track.colour or accent) + (round(255 * seen),)) if len(piece) >= 2 else None

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a <= 0:
            return
        w, h = canvas.size
        to_frame, k = self._camera.transform_at(t), w / ctx.theme.reference_width
        shown = [(tr, *got) for tr in self._tracks if (got := self._piece(tr, to_frame, t, ctx.theme.accent, a))]
        if not shown:
            return
        pad = max(max(tr.width, tr.head * 2) for tr, _, _ in shown) * k + 2
        xs, ys = [p[0] for _, piece, _ in shown for p in piece], [p[1] for _, piece, _ in shown for p in piece]
        x0, y0, x1, y1 = max(0, int(min(xs) - pad)), max(0, int(min(ys) - pad)), min(w, int(max(xs) + pad) + 1), min(h, int(max(ys) + pad) + 1)
        if x1 <= x0 or y1 <= y0:
            return
        layer = Image.new("RGBA", ((x1 - x0) * SUPER, (y1 - y0) * SUPER), (0, 0, 0, 0))
        draw = ImageDraw.Draw(layer)
        for tr, piece, rgba in shown:
            pts = [((x - x0) * SUPER, (y - y0) * SUPER) for x, y in piece]
            draw.line(pts, fill=rgba, width=max(1, round(tr.width * k * SUPER)), joint="curve")
            if tr.head:
                r, (x, y) = tr.head * k * SUPER, pts[-1]
                draw.ellipse((x - r, y - r, x + r, y + r), fill=rgba)
        full = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        full.paste(layer.reduce(SUPER), (x0, y0))
        canvas.composite(full)
