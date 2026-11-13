import tempfile
import unittest
import wave
from pathlib import Path

from vidkit.audio import WaveTrackWriter
from vidkit.core import VidkitError
from vidkit.media import FfmpegTrackCutter, MediaError
from vidkit.project.impl.video_scene_cli import slices_of
from vidkit.scene import Slot


class Video:
    scene_names = ("SC-1", "SC-2", "SC-3")
    slots = (Slot(0, 30), Slot(30, 60), Slot(90, 45))


class TestVideoScene(unittest.TestCase):
    def test_a_scene_is_cut_from_where_its_slot_starts_to_where_the_next_starts(self):
        """VK-59: `SC-2` is frames 30 to 89 and the last scene runs to the end of the video; the names may be written in any case and come back as the video spells them."""
        self.assertEqual(slices_of(Video, ["sc-2", "SC-3"]), [("SC-2", 30, 60), ("SC-3", 90, 45)])

    def test_a_scene_the_video_does_not_have_is_an_error_that_lists_the_names(self):
        """VK-59: a wrong scene name stops the command before anything is rendered, and the message gives the names to choose from."""
        with self.assertRaises(VidkitError) as cm:
            slices_of(Video, ["SC-1", "SC-9"])
        self.assertIn("SC-9", str(cm.exception))
        self.assertIn("SC-1, SC-2, SC-3", str(cm.exception))


class TestTrackCutter(unittest.TestCase):
    def test_the_cutter_writes_the_part_asked_for_and_leaves_the_source_alone(self):
        """VK-59: 1 s cut from 1 s into a 3 s track is a 1 s WAV file at the same rate; the source keeps its length; a negative start or no length is refused."""
        with tempfile.TemporaryDirectory() as tmp:
            source = WaveTrackWriter(44100).silence(Path(tmp) / "all.wav", 3.0)
            part = FfmpegTrackCutter().cut(source, 1.0, 1.0, Path(tmp) / "part.wav")
            with wave.open(str(part)) as w, wave.open(str(source)) as s:
                self.assertAlmostEqual(w.getnframes() / w.getframerate(), 1.0, delta=0.05)
                self.assertEqual((w.getframerate(), s.getnframes()), (44100, 3 * 44100))
            for start, seconds in ((-1.0, 1.0), (0.0, 0.0)):
                with self.subTest((start, seconds)), self.assertRaises(MediaError):
                    FfmpegTrackCutter().cut(source, start, seconds, Path(tmp) / "bad.wav")

    def test_the_cutter_takes_the_part_that_begins_where_asked_not_the_start_of_the_file(self):
        """VK-59 (independent review, 2026-11-13: a cut from second 0 was not caught): in a track that is silent for 1 s and then a loud tone, the second beginning at 1 s is
        loud and the second beginning at 0 s is silent."""
        from tests.fakes.voices import rms, write_voice
        with tempfile.TemporaryDirectory() as tmp:
            write_voice(Path(tmp) / "t.wav", [(1.0, 20000)], gap=0.2, lead=1.0, tail=0.2)
            late = FfmpegTrackCutter().cut(Path(tmp) / "t.wav", 1.1, 0.8, Path(tmp) / "late.wav")
            early = FfmpegTrackCutter().cut(Path(tmp) / "t.wav", 0.0, 0.8, Path(tmp) / "early.wav")
            loud, quiet = rms(late, 0.0, 0.7), rms(early, 0.0, 0.7)
        self.assertGreater(loud, 1000)
        self.assertLess(quiet, 50)


if __name__ == "__main__":
    unittest.main()
