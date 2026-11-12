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


class TestLoudnessFilter(unittest.TestCase):
    def test_loudness_adds_one_loudnorm_after_the_mix_and_without_it_there_is_none(self):
        from vidkit.core import Loudness
        cues = [SoundCue(Path("a.wav"), 0.0, 0.0)]
        plain = FfmpegSoundMixer.command("ffmpeg", cues, 2.0, Path("o.wav"))
        set_ = FfmpegSoundMixer.command("ffmpeg", cues, 2.0, Path("o.wav"), 48000, Loudness(-14.0, -1.5))
        self.assertNotIn("loudnorm", " ".join(plain))
        graph = set_[set_.index("-filter_complex") + 1]
        self.assertEqual(graph.count("loudnorm"), 1)
        self.assertIn("loudnorm=I=-14:TP=-1.5", graph)
        self.assertLess(graph.index("amix"), graph.index("loudnorm"))
        self.assertEqual(set_[set_.index("-map") + 1], "[m]")

    def test_loudness_refuses_values_that_cannot_be_measured(self):
        from vidkit.core import Loudness
        for args in ((-80.0,), (5.0,), (-14.0, 1.0)):
            with self.assertRaises(ValueError):
                Loudness(*args)


class TestClipAndSpeed(unittest.TestCase):
    def graph(self, cue):
        cmd = FfmpegSoundMixer.command("ffmpeg", [cue], 5.0, Path("o.wav"))
        return cmd[cmd.index("-filter_complex") + 1]

    def test_a_clip_and_a_speed_become_atrim_and_atempo_before_the_gain_and_the_delay(self):
        """VK-25: a cue with clip 1.0 to 2.5 s and speed 1.5 gets `atrim` with a zeroed clock and `atempo=1.5` ahead of its `volume` and `adelay`; a plain cue gets neither."""
        graph = self.graph(SoundCue(Path("a.wav"), 1.0, -6.0, clip=(1.0, 2.5), speed=1.5))
        self.assertIn("atrim=start=1:end=2.5,asetpts=PTS-STARTPTS,atempo=1.5,volume=-6dB,adelay=1000|1000", graph)
        plain = self.graph(SoundCue(Path("a.wav"), 1.0, -6.0))
        self.assertNotIn("atrim", plain)
        self.assertNotIn("atempo", plain)

    def test_a_speed_or_a_clip_the_filters_cannot_do_is_refused(self):
        """VK-25: a speed outside 0.5 to 2.0 and a clip that ends before it starts are ValueErrors at construction."""
        for kw in ({"speed": 0.4}, {"speed": 2.1}, {"clip": (2.0, 1.0)}, {"clip": (-1.0, 1.0)}):
            with self.assertRaises(ValueError):
                SoundCue(Path("a.wav"), 0.0, **kw)
