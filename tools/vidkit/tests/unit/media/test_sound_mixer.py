import unittest
from pathlib import Path

from vidkit.core import SoundCue
from vidkit.media import FfmpegSoundMixer


class TestMixCommand(unittest.TestCase):
    def test_each_cue_is_delayed_and_set_to_its_gain_and_the_mix_is_not_normalised(self):
        """Sound mixer (loudness and voice levels are not covered here): a cue at 1.25 s with -19 dB gets `adelay=1250|1250` and `volume=-19dB`; amix does not normalise (a cue keeps its level); the output is
        the length asked for."""
        cmd = FfmpegSoundMixer.command("ffmpeg", [SoundCue(Path("a.mp3"), 1.25, -19.0), SoundCue(Path("b.mp3"), 0.0, -22.0)], 4.0, Path("o.wav"))
        graph = cmd[cmd.index("-filter_complex") + 1]
        self.assertIn("volume=-19dB,adelay=1250|1250", graph)
        self.assertIn("volume=-22dB,adelay=0|0", graph)
        self.assertIn("amix=inputs=3:normalize=0", graph)
        self.assertEqual((cmd[cmd.index("-t") + 1], cmd[-1], cmd[cmd.index("-c:a") + 1]), ("4", "o.wav", "pcm_s16le"))

    def test_cue_rejects_a_negative_start(self):
        with self.assertRaises(ValueError):
            SoundCue(Path("a.mp3"), -0.1)
