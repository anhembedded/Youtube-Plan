"""Makes subtitles from a voice file and its script."""
from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from ..contracts.voice import CaptionSplitter, SubtitleMaker, VoiceTimeline
from ..models.cue import Cue
from ..models.voice import SubtitleDraft

__all__ = ["VoiceSubtitleMaker"]


class VoiceSubtitleMaker(SubtitleMaker):
    """Captions for every sentence of the timeline. It notes, for a listen, each sentence whose length differs by more than `tolerance` from what its share of the
    characters predicts (the voice and the script may disagree there) and each caption read faster than `max_cps` characters a second (TX-1, SRC-195).

    >>> VoiceSubtitleMaker.make.__name__
    'make'
    """

    def __init__(self, timeline: VoiceTimeline, captions: CaptionSplitter, tolerance: float = 0.4, max_cps: float = 20.0) -> None:
        self._timeline, self._captions, self._tolerance, self._cps = timeline, captions, tolerance, max_cps

    def make(self, scenes: Sequence[tuple[str, str]], voice: Path) -> SubtitleDraft:
        spans = self._timeline.spans(scenes, voice)
        speech = (spans[-1].end - spans[0].start) / (sum(len(s.text) for s in spans) or 1)
        cues: list[Cue] = []
        notes: list[str] = []
        for k, span in enumerate(spans, 1):
            expected = speech * len(span.text)
            if expected > 0 and abs((span.end - span.start) / expected - 1) > self._tolerance:
                notes.append(f"{span.scene} sentence {k} ({span.start:.2f}-{span.end:.2f} s) is {span.end - span.start:.2f} s, its words suggest {expected:.2f} s: listen to it")
            for cue in self._captions.split(span.text, span.start, span.end, span.pauses):
                cps = len(cue.text) / max(cue.end - cue.start, 0.01)
                if cps > self._cps:
                    notes.append(f"the caption at {cue.start:.2f} s reads {cps:.1f} characters per second (over {self._cps:g})")
                cues.append(cue)
        return SubtitleDraft(tuple(cues), tuple(notes))
