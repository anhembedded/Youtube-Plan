import tempfile
import unittest
from pathlib import Path

from vidkit.audio import AudioError, Cue, DeliveryCueClipper, SrtReader, SrtWriter

C = DeliveryCueClipper()


def times(cues):
    return [(c.start, c.end, c.text) for c in cues]


class TestDeliveryCueClipper(unittest.TestCase):
    def test_cues_are_sorted_held_inside_the_stretch_and_timed_from_its_start(self):
        """VK-103: out of order, overlapping and running past the end."""
        cues = [Cue(4.0, 9.0, "late"), Cue(1.0, 7.0, "first"), Cue(6.0, 8.0, "outside")]
        self.assertEqual(times(C.clip(cues, 2.0, 3.0)), [(0.0, 3.0, "first"), (2.0, 3.0, "late")])

    def test_cues_outside_of_no_length_or_empty_are_dropped(self):
        """VK-103"""
        cues = [Cue(0.0, 1.0, "before"), Cue(2.0, 2.0003, "tiny"), Cue(2.5, 3.0, "  "), Cue(5.0, 6.0, "after")]
        self.assertEqual(C.clip(cues, 2.0, 3.0), [])
        self.assertEqual(C.clip([], 0.0, 3.0), [])

    def test_markup_is_an_error(self):
        """VK-103: ffmpeg would rewrite these words."""
        for words in ("<i>a</i>", "{\\an8}a", "a\\Nb", "a\\hb"):
            with self.assertRaises(AudioError):
                C.clip([Cue(0.0, 1.0, words, (words,))], 0.0, 2.0)

    def test_line_breaks_are_kept_in_the_delivery_file_and_not_by_default(self):
        """VK-103"""
        cues = C.clip([Cue(0.0, 1.0, "a b", (" a ", "", "b"))], 0.0, 2.0)
        self.assertEqual(cues[0].lines, ("a", "b"))
        with tempfile.TemporaryDirectory() as tmp:
            kept = SrtWriter().write(cues, Path(tmp) / "k.srt", keep_lines=True)
            self.assertEqual(SrtReader().read(kept)[0].lines, ("a", "b"))
            joined = SrtWriter().write(cues, Path(tmp) / "j.srt")
            self.assertEqual(SrtReader().read(joined)[0].lines, ("a b",))
