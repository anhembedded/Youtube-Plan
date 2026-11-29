"""Unit tests for EstimatedSubtitleReader (D-180, VK-101)."""
from __future__ import annotations

import unittest
from pathlib import Path

from vidkit.audio import EstimatedSubtitleReader, PacingRules, PauseMark, PauseMarkReader, ScriptVoiceReader


class _FakeVoices(ScriptVoiceReader):
    def __init__(self, items: list[tuple[str, str]]) -> None:
        self._items = items

    def read(self, path: Path) -> list[tuple[str, str]]:
        return list(self._items)


class _FakeMarks(PauseMarkReader):
    def __init__(self, items: list[PauseMark]) -> None:
        self._items = items

    def read(self, path: Path) -> list[PauseMark]:
        return list(self._items)


class TestEstimatedSubtitleReader(unittest.TestCase):
    """VK-101: verify sentence splitting, pause marks, syllable counting, floor and gaps."""

    def _reader(self, items, marks=None, lang="en", rules=None, rate=None):
        return EstimatedSubtitleReader(_FakeVoices(items), _FakeMarks(marks or []), Path("s.md"), lang, rules or PacingRules(), rate=rate)

    def test_splits_on_sentence_end_including_after_closing_quote(self):
        cues = self._reader([("SC-1", 'He said "go." Then stop! Why? Wait… “Done.” Really.')]).read(Path("x"))
        self.assertEqual([c.text for c in cues], ['He said "go."', "Then stop!", "Why?", "Wait…", "“Done.”", "Really."])

    def test_mark_at_word_zero_splits_after_first_word(self):
        cues = self._reader([("SC-1", "One two three.")], marks=[PauseMark("SC-1", 0, "long")]).read(Path("x"))
        self.assertEqual([c.text for c in cues], ["One", "two three."])

    def test_mark_at_last_word_replaces_scene_gap(self):
        rules = PacingRules(lead=0.5, scene_gap=1.0, silence=(4.0, 4.0))
        cues = self._reader([("SC-1", "One."), ("SC-2", "Two.")], marks=[PauseMark("SC-1", 0, "silence")], rules=rules).read(Path("x"))
        self.assertAlmostEqual(cues[1].start - cues[0].end, 4.0)

    def test_two_marks_on_same_word_pick_longer_pause(self):
        rules = PacingRules(short=(0.4, 0.4), long=(2.0, 2.0), lead=0.0)
        cues = self._reader([("SC-1", "One two.")], marks=[PauseMark("SC-1", 0, "short"), PauseMark("SC-1", 0, "long")], rules=rules).read(Path("x"))
        self.assertAlmostEqual(cues[1].start - cues[0].end, 2.0)

    def test_vietnamese_counts_one_syllable_per_word(self):
        rules = PacingRules(syllables_per_second=2.0, lead=0.0)
        cues = self._reader([("SC-1", "Mot hai ba bon.")], lang="vi", rules=rules).read(Path("x"))
        self.assertAlmostEqual(cues[0].end - cues[0].start, 2.0)

    def test_english_counts_vowel_clusters(self):
        rules = PacingRules(syllables_per_second=1.0, lead=0.0)
        cues = self._reader([("SC-1", "handle.")], lang="en", rules=rules).read(Path("x"))
        self.assertAlmostEqual(cues[0].end - cues[0].start, 2.0)

    def test_digits_count_each_digit_as_one_syllable(self):
        rules = PacingRules(syllables_per_second=2.0, lead=0.0)
        cues = self._reader([("SC-1", "1964.")], lang="en", rules=rules).read(Path("x"))
        self.assertAlmostEqual(cues[0].end - cues[0].start, 2.0)

    def test_cue_duration_has_0_8s_floor(self):
        rules = PacingRules(syllables_per_second=10.0, lead=0.0)
        cues = self._reader([("SC-1", "Go.")], rules=rules).read(Path("x"))
        self.assertAlmostEqual(cues[0].end - cues[0].start, 0.8)

    def test_lead_offsets_first_cue_start(self):
        rules = PacingRules(lead=1.25)
        cues = self._reader([("SC-1", "Hello world.")], rules=rules).read(Path("x"))
        self.assertAlmostEqual(cues[0].start, 1.25)

    def test_explicit_rate_overrides_rules(self):
        rules = PacingRules(syllables_per_second=10.0, lead=0.0)
        cues = self._reader([("SC-1", "Mot hai ba bon.")], lang="vi", rules=rules, rate=1.0).read(Path("x"))
        self.assertAlmostEqual(cues[0].end - cues[0].start, 4.0)
