"""Subject-centered reframer for 16:9 and 9:16 from one project (VK-124)."""
from __future__ import annotations

from vidkit.core import VidkitError

from ..contracts.reframer import FormatReframer
from ..models.intent_models import PictureMeta

__all__ = ["SubjectReframer"]


class SubjectReframer(FormatReframer):
    """Centers the target aspect crop on `subjects[focus]` and clamps inside picture bounds.

    >>> pic = PictureMeta("VA-01", (1920, 1080), (("hero", (100, 200, 500, 800)),))
    >>> SubjectReframer().reframe(pic, (9, 16), "hero")
    (303.75, 540.0, 607.5, 1080.0)
    """

    def reframe(self, pic: PictureMeta, target_aspect: tuple[int, int],
                focus: str | None = None, file: str = "", scene: str = "") -> tuple[float, float, float, float]:
        pw, ph = pic.size
        aw, ah = target_aspect
        if aw <= 0 or ah <= 0:
            raise VidkitError("target aspect must be positive", file=file or None, scene=scene or None, fix="use (16, 9) or (9, 16)")
        ratio = aw / ah
        if pw / ph >= ratio:
            ch = float(ph)
            cw = ch * ratio
        else:
            cw = float(pw)
            ch = cw / ratio
        subjects = dict(pic.subjects)
        if focus and focus in subjects:
            x0, y0, x1, y1 = subjects[focus]
            cx, cy = (x0 + x1) / 2.0, (y0 + y1) / 2.0
        else:
            cx, cy = pw / 2.0, ph / 2.0
        cx = max(cw / 2.0, min(pw - cw / 2.0, cx))
        cy = max(ch / 2.0, min(ph - ch / 2.0, cy))
        return round(cx, 2), round(cy, 2), round(cw, 2), round(ch, 2)
