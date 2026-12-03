"""Turns the times written in a scene file into scene seconds, using the voice."""
from __future__ import annotations

from collections.abc import Mapping, Sequence

from vidkit.audio import Cue, SceneAligner, SceneSpan
from vidkit.core import VidkitError

from ..contracts.video_builder import MomentResolver

__all__ = ["SpeechMomentResolver"]


class SpeechMomentResolver(MomentResolver):
    """A number is scene seconds, `"end"` the length of the scene, and `{"say": phrase, "plus": x}` the second the phrase starts to be said (`"end": true`: the second its last word is done) (looked up in the subtitles by
    the injected aligner) relative to the start of the scene, plus `x`; a phrase that has a version in `phrases` (the table of the language of the voice) is looked up by that.

    >>> SpeechMomentResolver.at.__name__
    'at'
    """

    def __init__(self, aligner: SceneAligner, cues: Sequence[Cue], texts: Mapping[str, str], spans: Mapping[str, SceneSpan],
                 phrases: Mapping[str, str] | None = None, translated: bool = False) -> None:
        self._aligner, self._cues, self._texts, self._spans, self._phrases = aligner, tuple(cues), texts, spans, dict(phrases or {})
        self._translated = translated

    def at(self, scene: str, moment: object) -> float:
        if scene not in self._spans:
            raise VidkitError(f"the scene {scene} is not in the script", scene=scene, fix="use the scene names of the script table")
        span = self._spans[scene]
        if isinstance(moment, (int, float)) and not isinstance(moment, bool):
            return float(moment)
        if moment == "end":
            return span.end - span.start
        if isinstance(moment, dict) and "say" in moment:
            phrase = self._phrases.get(str(moment["say"]), str(moment["say"]))     # the same moment in the language of the voice (VK-38)
            if self._translated and str(moment["say"]) not in self._phrases:
                raise VidkitError(f"the phrase {moment['say']!r} has no version in `phrases` for the language of the voice", scene=scene,
                                  fix=f'add "{moment["say"]}" to `phrases.<language>` in the scene file, written as the voice says it')
            said = self._aligner.time_of(phrase, self._texts[scene], span, self._cues, end=moment.get("end") is True)
            return said - span.start + float(moment.get("plus", 0.0))
        raise VidkitError(f"a time must be a number, \"end\" or {{\"say\": ...}}, got {moment!r}", scene=scene, fix="write the time as seconds or as a phrase of the voice-over")
