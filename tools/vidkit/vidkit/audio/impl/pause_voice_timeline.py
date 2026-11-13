"""Places the sentences of a script on a voice file."""
from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from ..contracts.voice import PauseDetector, SentenceSplitter, SentenceTimer, VoiceTimeline
from ..models.errors import AudioError
from ..models.voice import SentenceSpan

__all__ = ["PauseVoiceTimeline"]


class PauseVoiceTimeline(VoiceTimeline):
    """The words come from the script (the voice reads them as written); only the timing comes from the audio: the pauses are found by the injected detector and
    matched to the sentences by the injected timer. `noise_db` and `min_seconds` are the detector's thresholds (the old `make_srt.py` used -35 dB and 0.18 s).

    >>> PauseVoiceTimeline.spans.__name__
    'spans'
    """

    def __init__(self, splitter: SentenceSplitter, timer: SentenceTimer, detector: PauseDetector, noise_db: float = -35.0, min_seconds: float = 0.18) -> None:
        self._splitter, self._timer, self._detector, self._noise, self._min = splitter, timer, detector, noise_db, min_seconds

    def spans(self, scenes: Sequence[tuple[str, str]], voice: Path) -> list[SentenceSpan]:
        sentences = [(name, s) for name, text in scenes for s in self._splitter.split(text)]
        if not sentences:
            raise AudioError("the script has no sentences", file=str(voice), fix="check that the scene table has voice-over text")
        pauses = self._detector.pauses(voice, self._noise, self._min)
        try:
            times = self._timer.time([s for _, s in sentences], pauses)
        except AudioError as e:
            raise AudioError(e.message, file=str(voice), fix=e.fix) from e
        return [SentenceSpan(name, s, a, b, tuple(g for g in pauses.gaps if a < g.start and g.end < b)) for (name, s), (a, b) in zip(sentences, times)]
