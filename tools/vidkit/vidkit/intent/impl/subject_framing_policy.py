"""Default framing policy: compute camera `(cx, cy, w0, w1)` from subject boxes and named moves."""
from __future__ import annotations

from vidkit.core import VidkitError

from ..contracts.framing_policy import FramingPolicy
from ..models.intent_models import IntentPack, PictureMeta

__all__ = ["SubjectFramingPolicy"]


class SubjectFramingPolicy(FramingPolicy):
    """Computes camera boxes from `PictureMeta.subjects` and `IntentPack.moves`.

    >>> pic = PictureMeta("VA-01", (1600, 900), (("hero", (200, 100, 600, 500)),))
    >>> pack = IntentPack("T", moves=(("push", (("of", "subject"), ("from", 1.1), ("to", 0.95))),))
    >>> SubjectFramingPolicy().frame(pic, "push", "hero", pack)
    (400.0, 300.0, 440.0, 380.0)
    """

    def frame(self, picture: PictureMeta, move_name: str, focus: str | None,
              pack: IntentPack, pointer: str = "", scene: str = "", file: str = "") -> tuple[float, float, float, float]:
        """Return `(cx, cy, w0, w1)` in source-image pixels."""
        moves = {k: dict(v) for k, v in pack.moves}
        if move_name not in moves:
            raise VidkitError(
                f"unknown move {move_name!r}", file=file or None, scene=scene or None, pointer=pointer or None,
                fix=f"choose one of {sorted(moves) or ['push', 'pull']} in the niche pack",
            )
        move = moves[move_name]
        pw, ph = picture.size
        aw, ah = pack.aspect
        if move.get("of") == "subject":
            subjects = dict(picture.subjects)
            if not focus or focus not in subjects:
                raise VidkitError(
                    f"unknown subject {focus!r} on picture {picture.picture_id!r}",
                    file=file or None, scene=scene or None, pointer=pointer or None,
                    fix=f"declare {focus or 'subject'!r} under pictures[{picture.picture_id!r}].subjects",
                )
            x0, y0, x1, y1 = subjects[focus]
            cx, cy, base = (x0 + x1) / 2.0, (y0 + y1) / 2.0, float(x1 - x0)
        else:
            cx, cy, base = pw / 2.0, ph / 2.0, float(max(pw, ph * aw / ah))
        return round(cx, 1), round(cy, 1), round(base * float(move["from"]), 1), round(base * float(move["to"]), 1)
