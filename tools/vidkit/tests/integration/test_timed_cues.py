import tempfile
import unittest
from pathlib import Path


class TestTimedCueMix(unittest.TestCase):
    def test_a_looped_cue_fills_its_time_fades_in_and_out_and_is_silent_after(self):
        """VK-64: a half-second tone looped for 3 s from second 1 with fades of 0.5 s mixes into a 6 s track that is silent before 1 s, silent at the first and last 0.1 s of the
        cue (fades), loud in the middle (the loop has no gap) and silent after 4 s."""
        import math
        import wave
        from vidkit.core import SoundCue
        from vidkit.media import FfmpegSoundMixer
        with tempfile.TemporaryDirectory() as tmp:
            tone, out = Path(tmp) / "tone.wav", Path(tmp) / "mix.wav"
            with wave.open(tone.as_posix(), "wb") as w:
                w.setnchannels(1), w.setsampwidth(2), w.setframerate(48000)
                w.writeframes(b"".join(int(12000 * math.sin(2 * math.pi * 440 * i / 48000)).to_bytes(2, "little", signed=True) for i in range(24000)))
            FfmpegSoundMixer().mix([SoundCue(tone, 1.0, 0.0, loop=True, seconds=3.0, fade_in=0.5, fade_out=0.5)], 6.0, out)
            with wave.open(out.as_posix(), "rb") as r:
                raw, rate = r.readframes(r.getnframes()), r.getframerate()
            samples = [int.from_bytes(raw[i:i + 2], "little", signed=True) for i in range(0, len(raw), 4)]
            rms = lambda a, b: math.sqrt(sum(x * x for x in samples[int(a * rate):int(b * rate)]) / max(1, int((b - a) * rate)))
            self.assertLess(rms(0.0, 0.9), 50)
            self.assertLess(rms(1.0, 1.05), 2000)
            self.assertGreater(rms(1.8, 2.2), 4500)
            self.assertGreater(rms(2.4, 2.6), 4500)
            self.assertLess(rms(3.95, 4.0), 2000)
            self.assertLess(rms(4.1, 6.0), 50)


if __name__ == "__main__":
    unittest.main()
