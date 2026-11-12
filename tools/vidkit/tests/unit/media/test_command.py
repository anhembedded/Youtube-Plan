import unittest
from pathlib import Path, PureWindowsPath

from vidkit.core import Composition
from vidkit.media import EncodeProfile, FfmpegCommandBuilder

C = Composition(1080, 1920, 30, 2.0)
B = FfmpegCommandBuilder()


def opt(cmd, flag):
    return cmd[cmd.index(flag) + 1]


class TestCommand(unittest.TestCase):
    def test_command_describes_the_channel_format(self):
        """VK-03, VK-34: raw RGB24 frames of the composition's size and fps come in on stdin; the output is H.264 high 4.1, yuv420p, BT.709 limited."""
        cmd = B.build("ffmpeg", C, None, Path("out.mp4"), EncodeProfile.sample())
        self.assertEqual((opt(cmd, "-s"), opt(cmd, "-r"), opt(cmd, "-i"), opt(cmd, "-pix_fmt"), opt(cmd, "-profile:v"), opt(cmd, "-level")),
                         ("1080x1920", "30", "-", "rgb24", "high", "4.1"))
        self.assertIn("format=yuv420p", opt(cmd, "-vf"))
        self.assertEqual((opt(cmd, "-colorspace"), opt(cmd, "-color_range"), cmd[0], cmd[-1]), ("bt709", "tv", "ffmpeg", "out.mp4"))

    def test_quality_profiles_set_crf_and_bit_rate_cap(self):
        """VK-32 (quality levels only), D-028: sample is crf 23 under 1700 kbit/s, final is crf 18 under 3200 kbit/s with a buffer of twice the cap (the old QUALITY table)."""
        sample, final = (B.build("f", C, None, Path("o.mp4"), p) for p in (EncodeProfile.sample(), EncodeProfile.final()))
        self.assertEqual((opt(sample, "-crf"), opt(sample, "-maxrate"), opt(sample, "-bufsize")), ("23", "1700k", "3400k"))
        self.assertEqual((opt(final, "-crf"), opt(final, "-maxrate"), opt(final, "-bufsize"), opt(final, "-preset")), ("18", "3200k", "6400k", "slow"))

    def test_audio_adds_one_input_and_the_aac_stream_only_when_given(self):
        """VK-21: no audio gives no audio input and no audio codec; with audio there is one extra input and AAC, cut at the shorter stream."""
        silent, voiced = B.build("f", C, None, Path("o.mp4"), EncodeProfile.sample()), B.build("f", C, Path("v.wav"), Path("o.mp4"), EncodeProfile.sample())
        self.assertEqual((silent.count("-i"), "-c:a" in silent), (1, False))
        self.assertEqual((voiced.count("-i"), opt(voiced, "-c:a"), "-shortest" in voiced), (2, "aac", True))

    def test_paths_are_written_with_forward_slashes(self):
        """VK-34: a Windows path reaches ffmpeg with `/`, never with a backslash (a manifest and a command line must not depend on the system)."""
        win = Path(PureWindowsPath("C:/work/out/o.mp4").as_posix())
        cmd = B.build("f", C, win, win, EncodeProfile.sample())
        self.assertFalse(any("\\" in part for part in cmd))

    def test_profile_rejects_nonsense(self):
        with self.assertRaises(ValueError):
            EncodeProfile("x", 60, 1000, "fast")
        with self.assertRaises(ValueError):
            EncodeProfile("x", 20, 0, "fast")
