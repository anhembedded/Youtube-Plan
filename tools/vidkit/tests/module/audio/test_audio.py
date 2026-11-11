import tempfile
import unittest
import wave
from pathlib import Path

from vidkit.audio import WaveTrackWriter


class TestAudio(unittest.TestCase):
    def test_silent_track_has_requested_duration(self):
        """Prepares VK-21 to VK-25 (no required-level requirement at M0)."""
        with tempfile.TemporaryDirectory() as tmp:
            p = WaveTrackWriter(rate=8000).silence(Path(tmp) / "s.wav", 2.0)
            with wave.open(str(p)) as w:
                self.assertEqual(w.getnframes() / w.getframerate(), 2.0)
