import math
import struct
import tempfile
import unittest
import wave
from pathlib import Path

from vidkit.media import FfprobeAudioProbe, MediaError


class TestFfprobeAudioProbe(unittest.TestCase):
    def test_vk167_audio_probe_reads_the_length_of_a_sound_file(self):
        """VK-167: a sound file has a duration and one audio stream, no picture; a file that is not a sound file is a MediaError with a fix."""
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "t.wav"
            with wave.open(str(path), "wb") as w:
                w.setnchannels(1)
                w.setsampwidth(2)
                w.setframerate(8000)
                w.writeframes(b"".join(struct.pack("<h", int(8000 * math.sin(n / 5))) for n in range(12000)))
            facts = FfprobeAudioProbe().facts(path)
            self.assertAlmostEqual(facts.duration, 1.5, places=2)
            self.assertEqual((facts.video_streams, facts.audio_streams), (0, 1))
            bad = Path(tmp) / "x.txt"
            bad.write_text("not sound", encoding="utf-8")
            with self.assertRaises(MediaError) as cm:
                FfprobeAudioProbe().facts(bad)
            self.assertTrue(cm.exception.fix)


if __name__ == "__main__":
    unittest.main()
