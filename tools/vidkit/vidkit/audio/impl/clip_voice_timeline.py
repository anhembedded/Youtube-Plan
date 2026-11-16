"""Places the sentences of a script on a voice joined from one clip for each scene."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from pathlib import Path

from ..contracts.voice import PauseDetector, SentenceSplitter, SentenceTimer, VoiceTimeline
from ..models.errors import AudioError
from ..models.voice import Pause, Pauses, SentenceSpan

__all__ = ["ClipVoiceTimeline"]

EDGE = 0.05      # a silence this close to the start or the end of a window is the silence at its edge (as in `PauseSentenceTimer`)


class ClipVoiceTimeline(VoiceTimeline):
    """The same method as `PauseVoiceTimeline`, applied to each scene alone: the scene's sentences are matched only to the pauses inside the scene's window of the voice
    (where its clip was put), so a pause the voice makes inside a sentence cannot shift the sentences of the scenes after it. A scene of one sentence runs from the first
    to the last sound of its window. `scene_timers` gives a scene another timer than `timer` (a scene whose voice stops at a comma). `windows` is one `(start, end)` for each scene, in seconds on the clock of the voice file (`SceneVoiceJoiner.windows`).

    >>> ClipVoiceTimeline.spans.__name__
    'spans'
    """

    def __init__(self, splitter: SentenceSplitter, timer: SentenceTimer, detector: PauseDetector, windows: Sequence[tuple[float, float]], noise_db: float = -35.0,
                 min_seconds: float = 0.18, scene_timers: Mapping[str, SentenceTimer] | None = None) -> None:
        self._splitter, self._timer, self._detector, self._windows, self._noise, self._min = splitter, timer, detector, list(windows), noise_db, min_seconds
        self._scene_timers = dict(scene_timers or {})

    def spans(self, scenes: Sequence[tuple[str, str]], voice: Path) -> list[SentenceSpan]:
        if len(self._windows) != len(scenes):
            raise AudioError(f"{len(self._windows)} clips for {len(scenes)} scenes", file=str(voice), fix="give one clip for each scene of the script")
        pauses = self._detector.pauses(voice, self._noise, self._min)
        spans: list[SentenceSpan] = []
        for (name, text), (a, b) in zip(scenes, self._windows):
            sentences = self._splitter.split(text)
            if not sentences:
                raise AudioError(f"scene {name} has no sentences", file=str(voice), fix="check that the scene has voice-over text")
            inside = Pauses(tuple(Pause(max(g.start, a) - a, min(g.end, b) - a) for g in pauses.gaps if min(g.end, b) - max(g.start, a) > 1e-6), b - a)
            try:
                times = self._times(sentences, inside, self._scene_timers.get(name, self._timer))
            except AudioError as e:
                raise AudioError(f"scene {name}: {e.message}", file=str(voice), fix=e.fix) from e
            spans += [SentenceSpan(name, s, a + x, a + y, tuple(g for g in pauses.gaps if a + x < g.start and g.end < a + y)) for s, (x, y) in zip(sentences, times)]
        return spans

    @staticmethod
    def _times(sentences: list[str], pauses: Pauses, timer: SentenceTimer) -> list[tuple[float, float]]:
        if len(sentences) > 1:
            return timer.time(sentences, pauses)
        gaps = pauses.gaps
        lead = gaps[0].end if gaps and gaps[0].start < EDGE else 0.0
        tail = gaps[-1].start if gaps and gaps[-1].end >= pauses.total - EDGE else pauses.total
        return [(lead, tail)]
