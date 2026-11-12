import tempfile
import unittest
import wave
from pathlib import Path

from vidkit.audio import WaveTrackWriter


class TestAudio(unittest.TestCase):
    def test_silent_track_has_requested_duration(self):
        """Placeholder of the audio module tests from the skeleton (M0); the real ones are in `test_speech.py` and `test_voice.py`."""
        with tempfile.TemporaryDirectory() as tmp:
            p = WaveTrackWriter(rate=8000).silence(Path(tmp) / "s.wav", 2.0)
            with wave.open(str(p)) as w:
                self.assertEqual(w.getnframes() / w.getframerate(), 2.0)


class TestFreshnessEdges(unittest.TestCase):
    def test_equal_times_are_fresh_a_later_input_is_stale_and_a_missing_input_is_an_error(self):
        """VK-24: an output written at the same instant as its input is fresh (it is not made again), one millisecond older is stale, a missing output is stale and a
        missing input is an AudioError naming it."""
        import os
        import tempfile
        from pathlib import Path
        from vidkit.audio import AudioError, MtimeFreshness
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "in.wav", Path(tmp) / "out.srt"
            a.write_text("x", encoding="utf-8")
            b.write_text("y", encoding="utf-8")
            os.utime(b, ns=(1_000_000_000, 1_000_000_000))
            os.utime(a, ns=(1_000_000_000, 1_000_000_000))
            self.assertFalse(MtimeFreshness().is_stale(b, [a]))
            os.utime(a, ns=(1_001_000_000, 1_001_000_000))          # 1 ms later: Windows NTFS keeps time in 100 ns ticks, other file systems coarser
            self.assertTrue(MtimeFreshness().is_stale(b, [a]))
            self.assertTrue(MtimeFreshness().is_stale(Path(tmp) / "none.srt", [a]))
            with self.assertRaises(AudioError) as cm:
                MtimeFreshness().is_stale(b, [Path(tmp) / "gone.wav"])
            self.assertIn("gone.wav", str(cm.exception))
