import unittest
from pathlib import Path, PureWindowsPath

from vidkit.core import Composition, SubtitleTrack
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
        self.assertEqual((opt(cmd, "-g"), opt(cmd, "-sc_threshold"), "-movflags" in cmd), ("60", "0", False))

    def test_key_frame_distance_follows_the_fps_and_level_and_audio_rate_follow_the_profile(self):
        """D-076: nothing is fixed to 30 fps or to one level: 2 s of key frames is 120 frames at 60 fps; level and audio rate come from the profile."""
        prof = EncodeProfile("hd", 20, 9000, "medium", level="5.1", audio_kbps=192, keyframe_seconds=2.0)
        cmd = B.build("f", Composition(3840, 2160, 60, 1.0), Path("a.wav"), Path("o.mp4"), prof)
        self.assertEqual((opt(cmd, "-g"), opt(cmd, "-level"), opt(cmd, "-b:a")), ("120", "5.1", "192k"))

    def test_quality_profiles_set_crf_and_bit_rate_cap(self):
        """VK-32 (quality levels only), D-028: sample is crf 23 under 1700 kbit/s, final is crf 18 under 3200 kbit/s with a buffer of twice the cap (the old QUALITY table)."""
        sample, final = (B.build("f", C, None, Path("o.mp4"), p) for p in (EncodeProfile.sample(), EncodeProfile.final()))
        self.assertEqual((opt(sample, "-crf"), opt(sample, "-maxrate"), opt(sample, "-bufsize")), ("23", "1700k", "3400k"))
        self.assertEqual((opt(final, "-crf"), opt(final, "-maxrate"), opt(final, "-bufsize"), opt(final, "-preset")), ("18", "3200k", "6400k", "slow"))

    def test_hardware_encoders_keep_the_color_format_and_bitrate_caps(self):
        """VK-03, VK-32, EPIC-014D: nvenc, amf, qsv keep bt709, yuv420p, maxrate, bufsize and keyframe distance."""
        prof = EncodeProfile.final()
        nv = FfmpegCommandBuilder("h264_nvenc").build("f", C, None, Path("o.mp4"), prof)
        self.assertEqual((opt(nv, "-c:v"), opt(nv, "-rc"), opt(nv, "-cq"), opt(nv, "-maxrate"), opt(nv, "-preset")),
                         ("h264_nvenc", "vbr", "18", "3200k", "p6"))
        self.assertIn("-colorspace", nv)
        self.assertEqual(opt(nv, "-colorspace"), "bt709")

        amf = FfmpegCommandBuilder("h264_amf").build("f", C, None, Path("o.mp4"), prof)
        self.assertEqual((opt(amf, "-c:v"), opt(amf, "-usage"), opt(amf, "-quality"), opt(amf, "-maxrate")),
                         ("h264_amf", "transcoding", "quality", "3200k"))

        qsv = FfmpegCommandBuilder("h264_qsv").build("f", C, None, Path("o.mp4"), prof)
        self.assertEqual((opt(qsv, "-c:v"), opt(qsv, "-global_quality"), opt(qsv, "-preset"), opt(qsv, "-maxrate")),
                         ("h264_qsv", "18", "slower", "3200k"))

    def test_unknown_codec_is_rejected(self):
        with self.assertRaises(ValueError):
            FfmpegCommandBuilder("unknown_codec")

    def test_audio_adds_one_input_and_the_aac_stream_only_when_given(self):
        """Encoder command (audio input): no audio gives no audio input and no audio codec; with audio there is one extra input and AAC, and the output is cut at the video's length, never at the audio's (no `-shortest`)."""
        silent, voiced = B.build("f", C, None, Path("o.mp4"), EncodeProfile.sample()), B.build("f", C, Path("v.wav"), Path("o.mp4"), EncodeProfile.sample())
        self.assertEqual((silent.count("-i"), "-c:a" in silent), (1, False))
        self.assertEqual((voiced.count("-i"), opt(voiced, "-c:a"), "-shortest" in voiced, opt(voiced, "-t")), (2, "aac", False, "2"))

    def test_a_subtitle_track_is_mapped_named_and_switched_as_asked(self):
        """VK-103: every stream is named by a map; the track is SubRip with its language and name, on or off as asked, never left to the muxer."""
        for default, flag in ((True, "default"), (False, "0")):
            cmd = FfmpegCommandBuilder(subtitle=SubtitleTrack(Path("a.srt"), "vie", "Tieng Viet", default)).build("f", C, Path("v.wav"), Path("o.mkv"), EncodeProfile.sample())
            self.assertEqual([cmd[i + 1] for i, part in enumerate(cmd) if part == "-map"], ["0:v:0", "1:a:0", "2:s:0"])
            self.assertEqual((opt(cmd, "-c:s"), opt(cmd, "-disposition:s:0"), opt(cmd, "-disposition:v:0"), opt(cmd, "-disposition:a:0"), opt(cmd, "-default_mode"), opt(cmd, "-t")),
                             ("srt", flag, "default", "default", "passthrough", "2"))
            self.assertIn("language=vie", cmd)
            self.assertIn("title=Tieng Viet", cmd)
        silent = FfmpegCommandBuilder(subtitle=SubtitleTrack(Path("a.srt"), "eng", "English", True)).build("f", C, None, Path("o.mkv"), EncodeProfile.sample())
        self.assertEqual(([silent[i + 1] for i, part in enumerate(silent) if part == "-map"], opt(silent, "-t")), (["0:v:0", "1:s:0"], "2"))
        self.assertNotIn("-c:s", B.build("f", C, None, Path("o.mkv"), EncodeProfile.sample()))

    def test_paths_are_written_with_forward_slashes(self):
        """VK-34: a Windows path reaches ffmpeg with `/`, never with a backslash (a manifest and a command line must not depend on the system)."""
        win_audio, win_out = PureWindowsPath("C:\\work files\\v.wav"), PureWindowsPath("C:\\work files\\o.mp4")
        cmd = B.build("f", C, win_audio, win_out, EncodeProfile.sample())
        self.assertFalse(any("\\" in part for part in cmd))
        self.assertEqual((cmd[cmd.index("-i", cmd.index("-i") + 1) + 1], cmd[-1]), ("C:/work files/v.wav", "C:/work files/o.mp4"))

    def test_profile_rejects_nonsense(self):
        with self.assertRaises(ValueError):
            EncodeProfile("x", 60, 1000, "fast")
        with self.assertRaises(ValueError):
            EncodeProfile("x", 20, 0, "fast")
        with self.assertRaises(ValueError):
            EncodeProfile("x", 20, 1000, "fast", keyframe_seconds=0)
