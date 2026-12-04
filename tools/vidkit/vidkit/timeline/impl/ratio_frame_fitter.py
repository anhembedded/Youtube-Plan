"""A ratio frame to the crop a camera needs: grown to the video's shape, moved inside the picture, never with black bars (VK-164, CR-3)."""
from __future__ import annotations

from collections.abc import Mapping

from ..contracts.frame_fitter import FrameFitter
from ..models import EditFrame, TimelineError

__all__ = ["RatioFrameFitter"]


class RatioFrameFitter(FrameFitter):
    """`fit` works in pixels of the picture, then writes the centre and width back as ratios (`units: "ratio"` of VK-150).

    >>> RatioFrameFitter().fit(EditFrame(), (2000, 1000), (1000, 1000), {})
    (0.5, 0.5, 0.5)
    >>> RatioFrameFitter().fit(EditFrame(box=(0.0, 0.0, 0.5, 0.5)), (2000, 1000), (1000, 500), {})
    (0.25, 0.25, 0.5)
    """

    def fit(self, frame: EditFrame, picture_size: tuple[int, int], frame_size: tuple[int, int],
            subjects: Mapping[str, tuple[float, float, float, float]]) -> tuple[float, float, float]:
        pw, ph = picture_size
        aspect = frame_size[0] / frame_size[1]
        zoom = frame.zoom if frame.zoom is not None else 1.0
        if frame.box is not None:
            cx, cy, w, h = self._grown(frame.box, pw, ph, aspect)
        elif frame.focus is not None:
            cx, cy, w, h = self._focused(frame.focus, subjects, pw, ph, aspect)
        else:
            cx, cy, w, h = self._largest(pw, ph, aspect)
        w, h = w / zoom, h / zoom
        if frame.box is None and frame.focus is None:
            cx, cy = self._anchored(cx, cy, w, h, pw, ph, frame.anchor or "center")
        if w > pw + 1e-6 or h > ph + 1e-6:
            raise TimelineError(f"the frame needs {w:.0f} x {h:.0f} px of a {pw} x {ph} px picture", code="TL-07",
                                fix="use a smaller `box`, a larger `zoom`, or a picture that is wide enough for the video frame")
        cx, cy = min(max(cx, w / 2), pw - w / 2), min(max(cy, h / 2), ph - h / 2)
        return cx / pw, cy / ph, w / pw

    @staticmethod
    def _grown(box: tuple[float, float, float, float], pw: int, ph: int, aspect: float) -> tuple[float, float, float, float]:
        """The box grown around its centre to the video shape (it covers the box, the box is never cut)."""
        x0, y0, x1, y1 = box[0] * pw, box[1] * ph, box[2] * pw, box[3] * ph
        w, h = x1 - x0, y1 - y0
        if w / h < aspect:
            w = h * aspect
        else:
            h = w / aspect
        return (x0 + x1) / 2, (y0 + y1) / 2, w, h

    @staticmethod
    def _focused(name: str, subjects: Mapping[str, tuple[float, float, float, float]], pw: int, ph: int, aspect: float) -> tuple[float, float, float, float]:
        if name not in subjects:
            raise TimelineError(f"focus `{name}` is not a subject of the picture (it has: {', '.join(subjects) or 'none'})", code="TL-07",
                                fix="add the subject to `pictures.<id>.subjects`, or write a `box`")
        x0, y0, x1, y1 = subjects[name]
        _, _, w, h = RatioFrameFitter._largest(pw, ph, aspect)
        return (x0 + x1) / 2 * pw, (y0 + y1) / 2 * ph, w, h

    @staticmethod
    def _largest(pw: int, ph: int, aspect: float) -> tuple[float, float, float, float]:
        w = min(float(pw), ph * aspect)
        h = w / aspect
        return pw / 2, ph / 2, w, h

    @staticmethod
    def _anchored(cx: float, cy: float, w: float, h: float, pw: int, ph: int, anchor: str) -> tuple[float, float]:
        """Without a box or a subject the crop sits where `anchor` says, on the sides where the picture has room."""
        if anchor == "left":
            return w / 2, cy
        if anchor == "right":
            return pw - w / 2, cy
        if anchor == "top":
            return cx, h / 2
        if anchor == "bottom":
            return cx, ph - h / 2
        return cx, cy
