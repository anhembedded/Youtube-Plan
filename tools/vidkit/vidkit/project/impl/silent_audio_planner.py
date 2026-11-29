"""Silent audio planner for voice-free storyboard renders (D-180, VK-101)."""
from __future__ import annotations

from vidkit.core import Loudness, SoundCue

from ..contracts.audio_planner import AudioPlanner

__all__ = ["SilentAudioPlanner"]


class SilentAudioPlanner(AudioPlanner):
    """Returns no sound cues and no loudness target so storyboard renders need no voice or SFX files (D-180).

    >>> SilentAudioPlanner().plan_sounds(None, None, {}, None, "")
    ()
    """

    def plan_sounds(self, spec, project, spans, resolver, file: str) -> tuple[SoundCue, ...]:
        """Return an empty tuple of sound cues without reading any audio files."""
        return ()

    def plan_loudness(self, spec) -> Loudness | None:
        """Return `None` (no loudness target)."""
        return None
