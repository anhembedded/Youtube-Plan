"""The delivery policy read from the frame of the composition (VK-104, D-185, D-186)."""
from __future__ import annotations

from vidkit.core import DeliveryPlan, VidkitError

from ..contracts.delivery import DeliveryPolicy
from ..models.video_project import VideoProject

__all__ = ["CompositionDeliveryPolicy"]


class CompositionDeliveryPolicy(DeliveryPolicy):
    """A wider frame is a long video (a track that is on, nothing drawn into the picture); a taller frame is a short one (words drawn into the picture, the track
    off so a player does not show them twice).

    >>> CompositionDeliveryPolicy().srt_name("v", "_preview", DeliveryPlan(True, True, False, "eng", "English"))
    'v_preview_CC_youtube.srt'
    """
    LANGUAGES = {"en": ("eng", "English"), "vi": ("vie", "Ti\u1ebfng Vi\u1ec7t")}

    def plan(self, project: VideoProject) -> DeliveryPlan:
        file = str(project.folder / "project.json")
        if project.width == project.height:
            raise VidkitError(f"the frame {project.width}x{project.height} is square: it is neither a long nor a short video", file=file,
                              fix="make `composition` wider than tall (long) or taller than wide (short)")
        if not project.speech:
            return DeliveryPlan(False, False, False, "", "")
        if project.lang not in self.LANGUAGES:
            raise VidkitError(f"there is no subtitle language for {project.lang!r}", file=file,
                              fix=f'use `lang` {" or ".join(sorted(self.LANGUAGES))}, or set "delivery": {{"speech": false}}')
        code, title = self.LANGUAGES[project.lang]
        short = project.height > project.width
        return DeliveryPlan(True, short, not short, code, title)

    def srt_name(self, name: str, suffix: str, plan: DeliveryPlan) -> str:
        return f"{name}{suffix}_CC_youtube.srt" if plan.burned else f"{name}{suffix}.srt"
