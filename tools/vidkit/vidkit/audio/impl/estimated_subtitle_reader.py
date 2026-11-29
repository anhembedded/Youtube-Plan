"""Estimated subtitle timing from script word counts and pause marks (D-180, VK-101)."""
from __future__ import annotations

import re
from pathlib import Path

from ..contracts.pacing import PauseMarkReader
from ..contracts.speech import ScriptVoiceReader, SubtitleReader
from ..models.cue import Cue
from ..models.pacing import PacingRules

__all__ = ["EstimatedSubtitleReader"]

_VOWEL_PATTERN = r"[aeiouy]+"
_TRAIL_QUOTES = "\"”’)]"
_END_PUNCT = (".", "?", "!", "…")


def _syllables(word: str, lang: str) -> int:
    """Count syllables in one word: digits count individually, `vi` is 1 per word, others count vowel clusters."""
    digits = sum(1 for ch in word if ch.isdigit())
    if digits:
        return digits
    if lang == "vi":
        return 1
    return max(1, len(re.findall(_VOWEL_PATTERN, word.lower())))


def _ends_sentence(word: str) -> bool:
    """True when `word` ends a sentence after stripping closing quotes/brackets."""
    cleaned = word.rstrip(_TRAIL_QUOTES)
    return bool(cleaned) and cleaned.endswith(_END_PUNCT)


def _gap(kind: str, rules: PacingRules) -> float:
    """Midpoint seconds for a pause `kind` in `rules`."""
    low, high = rules.range_of(kind)
    return (low + high) / 2.0


def _marks_by_word(marks: PauseMarkReader | None, script: Path, rules: PacingRules) -> dict[str, dict[int, str]]:
    """Map `scene -> {after_word: kind}`, keeping the longer pause if two marks share a word."""
    if marks is None:
        return {}
    by_scene: dict[str, dict[int, str]] = {}
    for mark in marks.read(script):
        scene_marks = by_scene.setdefault(mark.scene, {})
        prev = scene_marks.get(mark.after_word)
        if prev is None or _gap(mark.kind, rules) > _gap(prev, rules):
            scene_marks[mark.after_word] = mark.kind
    return by_scene


class EstimatedSubtitleReader(SubtitleReader):
    """Estimate `Cue` timings from a script and `PacingRules` before a voice exists (D-180).

    >>> EstimatedSubtitleReader.__name__
    'EstimatedSubtitleReader'
    """

    def __init__(self, voices: ScriptVoiceReader, marks: PauseMarkReader | None, script: Path, lang: str, rules: PacingRules, rate: float | None = None) -> None:
        self._voices = voices
        self._marks = marks
        self._script = script
        self._lang = lang
        self._rules = rules
        self._rate = rules.syllables_per_second if rate is None else rate
        if self._rate <= 0:
            raise ValueError(f"syllable rate must be above 0, got {self._rate}")

    def _scene_cues(self, text: str, marks: dict[int, str], t: float) -> tuple[list[Cue], float]:
        words = text.split()
        cues: list[Cue] = []
        buf: list[str] = []
        syl = 0
        for idx, word in enumerate(words):
            buf.append(word)
            syl += _syllables(word, self._lang)
            is_last = idx == len(words) - 1
            if not (_ends_sentence(word) or idx in marks or is_last):
                continue
            dur = max(0.8, syl / self._rate)
            cues.append(Cue(t, t + dur, " ".join(buf)))
            pause = _gap(marks[idx], self._rules) if idx in marks else (self._rules.scene_gap if is_last else _gap("short", self._rules))
            t += dur + pause
            buf, syl = [], 0
        return cues, t

    def read(self, path: Path) -> list[Cue]:
        """Return estimated cues for `self._script` (ignoring `path`)."""
        all_marks = _marks_by_word(self._marks, self._script, self._rules)
        t = self._rules.lead
        cues: list[Cue] = []
        for scene, text in self._voices.read(self._script):
            scene_cues, t = self._scene_cues(text, all_marks.get(scene, {}), t)
            cues.extend(scene_cues)
        return cues
