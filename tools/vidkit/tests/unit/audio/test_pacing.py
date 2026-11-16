import tempfile
import unittest
from pathlib import Path

from vidkit.audio import AudioError, Cue, CuePacingAnalyst, MarkdownPauseMarkReader, PacingRules, PauseMark

SCRIPT = """# Script

## 2. Scenes
| Scene | s | Voice |
|---|---|---|
| SC-1 | 0 | One two three. [nghỉ ngắn] Four five [FX-01] six. [nghi dai] Seven. [lặng] |
| SC-2 | 1 | Alpha beta. [nghỉ vừa] Gamma. |

## 7. Asset register
"""


class TestPauseMarkReader(unittest.TestCase):
    def test_tags_become_marks_after_the_words_written_before_them_and_other_tags_are_ignored(self):
        """VK-65: `[nghỉ ngắn]`, `[nghỉ vừa]`, `[nghỉ dài]`, `[lặng]` (accents optional, case free) are marks after the number of words before the tag, counted without the other tags;
        `[FX-01]` is not a pause."""
        with tempfile.TemporaryDirectory() as tmp:
            script = Path(tmp) / "s.md"
            script.write_text(SCRIPT, encoding="utf-8")
            marks = MarkdownPauseMarkReader().read(script)
        self.assertEqual(marks, (PauseMark("SC-1", 3, "short"), PauseMark("SC-1", 6, "long"), PauseMark("SC-1", 7, "silence"), PauseMark("SC-2", 2, "medium")))

    def test_marks_are_read_from_the_voice_bullet_of_scene_sub_headings(self):
        """VK-65: a script that gives each scene a sub-heading and a `- **Lời đọc:**` bullet gives the same marks as the table; the tags of the bullets that are not the voice are ignored."""
        text = ("## 2. Scenes\n### SC-1 · 0–8\n- **Lời đọc:** One two three. [nghỉ ngắn] Four five [FX-01] six. [nghi dai]\n- **Hình:** x [lặng]\n"
                "### SC-2 · 8–20\n- **Lời đọc:** Alpha beta. [nghỉ vừa] Gamma.\n## 7. Asset register\n")
        with tempfile.TemporaryDirectory() as tmp:
            script = Path(tmp) / "s.md"
            script.write_text(text, encoding="utf-8")
            marks = MarkdownPauseMarkReader().read(script)
        self.assertEqual(marks, (PauseMark("SC-1", 3, "short"), PauseMark("SC-1", 6, "long"), PauseMark("SC-2", 2, "medium")))

    def test_a_script_with_no_scene_table_is_an_error_naming_the_file(self):
        """VK-65, VK-42: a script with no scene table is an AudioError that names the file and the heading to add."""
        with tempfile.TemporaryDirectory() as tmp:
            script = Path(tmp) / "s.md"
            script.write_text("# nothing\n", encoding="utf-8")
            with self.assertRaises(AudioError) as caught:
                MarkdownPauseMarkReader().read(script)
        self.assertIn("s.md", str(caught.exception))

    def test_a_mark_with_a_wrong_kind_is_refused(self):
        """VK-65: a pause mark needs a kind of short, medium, long or silence."""
        with self.assertRaises(ValueError):
            PauseMark("SC-1", 3, "huge")


TEXTS = [("SC-1", "a b c d e f g h"), ("SC-2", "i j k l")]
RULES = PacingRules()


def cues(*spec):
    """`(start, end, words)` triples as cues."""
    return [Cue(a, b, " ".join(["w"] * n)) for a, b, n in spec]


class TestCuePacing(unittest.TestCase):
    def analyse(self, marks, spec, texts=TEXTS):
        return CuePacingAnalyst().analyse(texts, marks, cues(*spec), RULES)

    def test_a_pause_is_measured_against_the_range_of_its_kind(self):
        """VK-65: a `medium` mark at the end of a cue is fine when the gap to the next cue is 0.8 to 1.6 s, `PACE-SHORT` below and `PACE-LONG` above, with the gap and what to do in the message."""
        spec = [(0.0, 4.0, 4), (None, None, 4)]
        for gap, code in ((1.0, None), (0.4, "PACE-SHORT"), (2.5, "PACE-LONG")):
            with self.subTest(gap=gap):
                found = self.analyse([PauseMark("SC-1", 4, "medium")], [spec[0], (4.0 + gap, 8.0 + gap, 4)]).findings
                self.assertEqual([f.code for f in found], [code] if code else [])
                if code:
                    self.assertIn(f"{gap:.2f} s", found[0].message)

    def test_a_mark_inside_a_sentence_cannot_be_measured(self):
        """VK-65: a mark after word 2 of a cue that holds words 1 to 4 has no gap to measure: `PACE-MARK` says to put it at the end of a sentence."""
        found = self.analyse([PauseMark("SC-1", 2, "short")], [(0.0, 4.0, 4), (5.0, 9.0, 4)]).findings
        self.assertEqual([f.code for f in found], ["PACE-MARK"])

    def test_marks_of_the_second_scene_count_from_the_words_of_the_first(self):
        """VK-65: the word count of a mark is of its own scene, so a mark after word 2 of SC-2 follows word 10 of the whole script (cues of 8 and 2 and 2 words)."""
        spec = [(0.0, 8.0, 8), (9.0, 11.0, 2), (12.0, 14.0, 2)]
        found = self.analyse([PauseMark("SC-2", 2, "long")], spec).findings
        self.assertEqual([(f.code, f.scene) for f in found], [("PACE-SHORT", "SC-2")])

    def test_a_long_stretch_of_speech_without_a_breath_is_found_and_breaths_are_counted(self):
        """VK-65: cues with gaps under 0.8 s that run 30 s make one stretch; over the 25 s limit that is `PACE-RUN` at its start, in the scene it starts in; a gap of 0.8 s or more
        inside a scene is a breath (the gap between two scenes is not counted), and the scene numbers count them a minute and give the longest stretch."""
        spec = [(0.0, 10.0, 3), (10.3, 20.0, 3), (20.2, 30.0, 2), (31.0, 33.0, 2), (34.5, 36.0, 2)]
        report = self.analyse([], spec)
        self.assertEqual([(f.code, f.scene, f.second) for f in report.findings], [("PACE-RUN", "SC-1", 0.0)])
        first, second = report.stats
        self.assertEqual((first.scene, first.breaths, first.longest_run), ("SC-1", 0, 30.0))
        self.assertEqual((second.scene, second.breaths), ("SC-2", 1))

    def test_findings_come_in_the_order_of_the_voice(self):
        """VK-65: findings are sorted by second."""
        spec = [(0.0, 4.0, 4), (4.2, 8.0, 4), (11.0, 14.0, 4)]
        marks = [PauseMark("SC-1", 8, "short"), PauseMark("SC-1", 4, "long")]
        found = CuePacingAnalyst().analyse([("SC-1", "w " * 12)], marks, cues(*spec), RULES).findings
        self.assertEqual([f.second for f in found], sorted(f.second for f in found))


if __name__ == "__main__":
    unittest.main()
