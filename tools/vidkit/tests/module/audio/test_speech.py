import tempfile
import unittest
from pathlib import Path

from vidkit.audio import AudioError, Cue, MarkdownScriptVoiceReader, SceneSpan, SrtReader, SrtWriter, WordSceneAligner

SRT = "﻿1\r\n00:00:00,500 --> 00:00:02,500\r\nThis sword is old.\r\n\r\n2\r\n00:00:03,000 --> 00:00:05,000\r\nLook at the\r\nhandle, not the blade.\r\n\r\n3\r\n00:00:06,000 --> 00:00:08,000\r\nFollow us.\r\n"
SCRIPT = """# Script
## 1. Brief
| SC-9 | not here | x |
## 2. Scenes
| Scene | Time | Voice-over | Picture |
| :--- | :--- | :--- | :--- |
| SC-1 (S) | 0-8 | This sword is old. [FX-01] | a |
| SC-2 (C) | 8-20 | Look at the handle, not the blade. | b |
| SC-3 (A) | 20-30 | Follow us. | c |
## 3. Next
| SC-4 | 1 | not this | x |
"""


def write(tmp: Path, name: str, text: str) -> Path:
    path = tmp / name
    path.write_text(text, encoding="utf-8", newline="")
    return path


class TestSrt(unittest.TestCase):
    def test_srt_with_windows_line_endings_and_a_byte_order_mark_is_read_into_timed_cues(self):
        """Subtitles (reading and checking only; making them is later work): three cues with their seconds on the voice clock; the lines of a two-line cue are joined by a space."""
        with tempfile.TemporaryDirectory() as tmp:
            cues = SrtReader().read(write(Path(tmp), "a.srt", SRT))
        self.assertEqual(cues, [Cue(0.5, 2.5, "This sword is old."), Cue(3.0, 5.0, "Look at the handle, not the blade."), Cue(6.0, 8.0, "Follow us.")])

    def test_a_file_without_cues_or_with_a_bad_time_is_an_audio_error_naming_the_file(self):
        """Subtitles (reading and checking only; making them is later work): an empty file, a time line that is not a time and a cue that ends before it starts are errors with a fix."""
        with tempfile.TemporaryDirectory() as tmp:
            for text in ("nothing here\n", "1\n00:00 --> 00:01\nhi\n", "1\n00:00:05,000 --> 00:00:01,000\nhi\n"):
                with self.assertRaises(AudioError) as cm:
                    SrtReader().read(write(Path(tmp), "b.srt", text))
                self.assertIn("b.srt", str(cm.exception))
                self.assertIn("fix:", str(cm.exception))


class TestScriptVoice(unittest.TestCase):
    def test_the_voice_over_column_of_the_scene_table_is_read_without_tags_and_without_other_tables(self):
        """VK-10: the rows under the scene heading give (name, voice-over) in order, `[FX-01]` removed, rows of other sections ignored."""
        with tempfile.TemporaryDirectory() as tmp:
            rows = MarkdownScriptVoiceReader().read(write(Path(tmp), "s.md", SCRIPT))
        self.assertEqual(rows, [("SC-1", "This sword is old."), ("SC-2", "Look at the handle, not the blade."), ("SC-3", "Follow us.")])

    def test_a_script_without_the_table_is_an_error_and_the_template_words_are_parameters(self):
        """D-076: another heading, name pattern and column read another template; a script with no such table is an AudioError."""
        text = "## Cảnh\n| C1 | Xin chào bạn |\n| C2 | Tạm biệt |\n"
        with tempfile.TemporaryDirectory() as tmp:
            path = write(Path(tmp), "v.md", text)
            self.assertEqual(MarkdownScriptVoiceReader(heading=r"^## Cảnh", name_pattern=r"C\d", column=1).read(path), [("C1", "Xin chào bạn"), ("C2", "Tạm biệt")])
            with self.assertRaises(AudioError):
                MarkdownScriptVoiceReader().read(path)


SECTIONED = """# Script
## 1. Brief
### SC-9 — not here
- **Lời đọc:** nor this
## 2. Scenes
### SC-1 · 0–8 (S)
- **Lời đọc:** This sword is old. [FX-01]
- **Hình:** a, with a `|` pipe
### SC-2 · 8–20 (C)
- **Voice-over:** Look at the handle,
  not the blade.

  Then breathe. [nghỉ ngắn]
- **Dữ kiện:** F-1
### Ghi chú
- **Lời đọc:** not a scene
### SC-3 · 20–30 (A)
- **Hình:** c
- **Lời đọc:** Follow us.
## 3. Next
### SC-4 — not this
- **Lời đọc:** nor this
"""


class TestScriptVoiceSections(unittest.TestCase):
    def test_scenes_written_as_sub_headings_give_the_same_rows_as_a_table(self):
        """A scene is a sub-heading that starts with its name and a bullet `- **Lời đọc:**` (or `Voice-over`); lines that continue the bullet are joined, other
        bullets, other sub-headings and other sections are ignored, tags are removed."""
        with tempfile.TemporaryDirectory() as tmp:
            rows = MarkdownScriptVoiceReader().read(write(Path(tmp), "s.md", SECTIONED))
        self.assertEqual(rows, [("SC-1", "This sword is old."), ("SC-2", "Look at the handle, not the blade. Then breathe."), ("SC-3", "Follow us.")])

    def test_a_table_wins_over_sub_headings_and_the_label_is_a_parameter(self):
        """A script with scene rows is read as before; another label reads another bullet; with neither, the error says both ways to write a scene."""
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(MarkdownScriptVoiceReader().read(write(Path(tmp), "t.md", SCRIPT + SECTIONED))[0], ("SC-1", "This sword is old."))
            other = "## 2. Scenes\n### SC-1\n- **Text:** Hello there\n"
            self.assertEqual(MarkdownScriptVoiceReader(voice_label="text").read(write(Path(tmp), "o.md", other)), [("SC-1", "Hello there")])
            with self.assertRaises(AudioError) as cm:
                MarkdownScriptVoiceReader().read(write(Path(tmp), "n.md", "## 2. Scenes\nnothing\n"))
        self.assertIn("sub-heading", str(cm.exception))


class TestAligner(unittest.TestCase):
    CUES = [Cue(0.5, 2.5, "This sword is old."), Cue(3.0, 5.0, "Look at the handle, not the blade."), Cue(6.0, 8.0, "Follow us.")]
    SCENES = [("SC-1", "This sword is old."), ("SC-2", "Look at the handle, not the blade."), ("SC-3", "Follow us.")]

    def test_each_scene_starts_where_its_first_word_is_said_and_the_last_ends_with_the_tail(self):
        """VK-10: scene 1 starts at 0, scene 2 at the second its first word is said (3.0), scene 3 at 6.0; the last ends at the last cue plus the tail; spans
        are contiguous."""
        spans = WordSceneAligner().align(self.SCENES, self.CUES, tail=4.0)
        self.assertEqual(spans, [SceneSpan("SC-1", 0.0, 3.0), SceneSpan("SC-2", 3.0, 6.0), SceneSpan("SC-3", 6.0, 12.0)])

    def test_a_phrase_is_found_at_the_second_its_words_are_said(self):
        """VK-10: "the handle" in scene 2 (words: Look at the handle ...; seven words spread over 3.0 to 5.0) is word 2, said at 3.0 + 2 x 2/7."""
        aligner = WordSceneAligner()
        spans = aligner.align(self.SCENES, self.CUES)
        self.assertAlmostEqual(aligner.time_of("the handle", self.SCENES[1][1], spans[1], self.CUES), 3.0 + 2 * 2.0 / 7, places=9)
        self.assertAlmostEqual(aligner.time_of("Follow", self.SCENES[2][1], spans[2], self.CUES), 6.0, places=9)
        with self.assertRaises(AudioError):
            aligner.time_of("a different phrase", self.SCENES[1][1], spans[1], self.CUES)

    def test_words_that_differ_from_the_script_are_reported_at_the_first_difference(self):
        """Subtitles (reading and checking only; making them is later work): subtitles made from another text are refused with the word position, so a stale subtitle file cannot be used silently."""
        changed = [Cue(0.5, 2.5, "This blade is old."), *self.CUES[1:]]
        with self.assertRaises(AudioError) as cm:
            WordSceneAligner().align(self.SCENES, changed)
        self.assertIn("word 1", str(cm.exception))


class TestSrtWriter(unittest.TestCase):
    def test_stamp_rounds_to_the_millisecond_and_carries_hours(self):
        self.assertEqual(SrtWriter.stamp(0.0), "00:00:00,000")
        self.assertEqual(SrtWriter.stamp(59.9996), "00:01:00,000")
        self.assertEqual(SrtWriter.stamp(3661.5), "01:01:01,500")

    def test_written_cues_are_read_back_unchanged(self):
        cues = [Cue(0.0, 1.25, "Look at the handle"), Cue(1.25, 4.0, "two lines\nof words"), Cue(70.001, 71.0, "Cafe\u0301 \u00e9")]
        with tempfile.TemporaryDirectory() as tmp:
            path = SrtWriter().write(cues, Path(tmp) / "deep" / "a.srt")
            self.assertEqual(path.read_text(encoding="utf-8").split("\n")[:3], ["1", "00:00:00,000 --> 00:00:01,250", "Look at the handle"])
            self.assertNotIn(b"\r", path.read_bytes())
            back = SrtReader().read(path)
        self.assertEqual([(c.start, c.end) for c in back], [(c.start, c.end) for c in cues])
        self.assertEqual([c.text for c in back], ["Look at the handle", "two lines of words", cues[2].text])

    def test_no_cues_and_backwards_cue_are_refused_with_the_file_named(self):
        with tempfile.TemporaryDirectory() as tmp:
            for bad in ([], [Cue(2.0, 1.0, "x")]):
                with self.assertRaises(AudioError) as caught:
                    SrtWriter().write(bad, Path(tmp) / "b.srt")
                self.assertIn("b.srt", str(caught.exception))
            self.assertFalse((Path(tmp) / "b.srt").exists())


class TestReviewFixes(unittest.TestCase):
    """Defects found by the independent review of tasks P, Q, R (D-070)."""

    def test_regression_srt_milliseconds_are_a_fraction_not_a_count(self):
        """Review of P, Q, R (incident 2026-11-12): `00:00:01,5` is 1.5 s (it was read as 1.005 s) and `,050` is 0.05 s."""
        with tempfile.TemporaryDirectory() as tmp:
            cues = SrtReader().read(write(Path(tmp), "m.srt", "1\n00:00:01,5 --> 00:00:02,050\nhi\n"))
        self.assertEqual((cues[0].start, cues[0].end), (1.5, 2.05))

    def test_a_byte_order_mark_before_the_time_line_is_skipped(self):
        """Review of P, Q, R: with no cue number the mark sits in front of the time line, and the cue is still read."""
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bom.srt"
            path.write_bytes("﻿00:00:01,000 --> 00:00:02,000\nhi\n".encode("utf-8"))
            self.assertEqual(SrtReader().read(path), [Cue(1.0, 2.0, "hi")])

    def test_regression_an_escaped_pipe_and_a_glued_tag_keep_the_voice_over_whole(self):
        """Review of P, Q, R (incident 2026-11-12): `A \\| B` stays one cell (it was cut at the pipe) and `Look[FX-01].` becomes `Look.` (it became the two tokens `Look` and `.`)."""
        text = "## 2. Scenes\n| SC-1 | 0 | Look[FX-01]. A \\| B [FX-02] now |\n| SC-2 | 1 | Two |\n"
        with tempfile.TemporaryDirectory() as tmp:
            rows = MarkdownScriptVoiceReader().read(write(Path(tmp), "e.md", text))
        self.assertEqual(rows, [("SC-1", "Look. A | B now"), ("SC-2", "Two")])

    def test_a_scene_with_no_words_or_a_repeated_scene_name_is_an_error_naming_the_scene(self):
        """Review of P, Q, R: an empty voice-over cell (it was a raw KeyError) and a duplicate name (it gave overlapping spans) are AudioErrors with the scene."""
        cues = [Cue(0.0, 2.0, "one two")]
        for scenes, name in (([("SC-1", "one two"), ("SC-2", "")], "SC-2"), ([("SC-1", "one"), ("SC-1", "two")], "SC-1")):
            with self.assertRaises(AudioError) as cm:
                WordSceneAligner().align(scenes, cues)
            self.assertEqual(cm.exception.scene, name)

    def test_a_word_mismatch_names_the_scene_and_the_second(self):
        """Review of P, Q, R: the error of a changed word says which scene and when it is said (it gave only a word number)."""
        cues = [Cue(0.0, 2.0, "one two"), Cue(3.0, 5.0, "three four")]
        with self.assertRaises(AudioError) as cm:
            WordSceneAligner().align([("SC-1", "one two"), ("SC-2", "three FIVE")], cues)
        self.assertEqual((cm.exception.scene, cm.exception.second), ("SC-2", 4.0))


class TestPhraseEnd(unittest.TestCase):
    CUES = TestAligner.CUES
    SCENES = TestAligner.SCENES

    def test_vk151_end_of_a_phrase_is_where_its_last_word_is_done(self):
        """VK-151: "the handle" (words 2 and 3 of seven spread over 3.0 to 5.0) is done at 3.0 + 4 x 2/7; the last word of a cue is done at the end of the cue."""
        aligner = WordSceneAligner()
        spans = aligner.align(self.SCENES, self.CUES)
        self.assertAlmostEqual(aligner.time_of("the handle", self.SCENES[1][1], spans[1], self.CUES, end=True), 3.0 + 4 * 2.0 / 7, places=9)
        self.assertAlmostEqual(aligner.time_of("not the blade", self.SCENES[1][1], spans[1], self.CUES, end=True), 5.0, places=9)
        self.assertLess(aligner.time_of("the handle", self.SCENES[1][1], spans[1], self.CUES), aligner.time_of("the handle", self.SCENES[1][1], spans[1], self.CUES, end=True))
        with self.assertRaises(AudioError):
            aligner.time_of("no such phrase", self.SCENES[1][1], spans[1], self.CUES, end=True)

    def test_vk151_a_moment_of_scene_two_does_not_move_when_scene_one_is_said_longer(self):
        """VK-151: `{"say": ..., "end": true}` is relative to the start of its own scene, so lengthening the voice-over of scene 1 (every later cue moves) leaves it unchanged."""
        from vidkit.project.impl.speech_moment_resolver import SpeechMomentResolver
        moment = {"say": "the handle", "end": True, "plus": 0.1}

        def at(cues, scenes):
            aligner = WordSceneAligner()
            spans = aligner.align(scenes, cues)
            return SpeechMomentResolver(aligner, cues, dict(scenes), {s.name: s for s in spans}).at("SC-2", moment)

        later = [Cue(0.5, 4.5, "This sword is old."), Cue(5.0, 7.0, "Look at the handle, not the blade."), Cue(8.0, 10.0, "Follow us.")]
        self.assertAlmostEqual(at(self.CUES, self.SCENES), at(later, self.SCENES), places=9)
        self.assertAlmostEqual(at(self.CUES, self.SCENES), 4 * 2.0 / 7 + 0.1, places=9)
