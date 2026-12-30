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
        self.assertEqual((cmd[cmd.index("-t") + 1], cmd[-1], cmd[cmd.index("-c:a") + 1]), ("4.000000", "o.wav", "pcm_s16le"))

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

    def test_command_supports_float_intermediate_codec_and_measure_loudnorm(self):
        from unittest import mock
        from vidkit.core import Loudness
        cmd = FfmpegSoundMixer.command("ffmpeg", [SoundCue(Path("a.wav"), 0.0)], 2.0, Path("raw.wav"), codec="pcm_f32le")
        self.assertEqual(cmd[cmd.index("-c:a") + 1], "pcm_f32le")
        valid = '{"input_i": "-18.2", "input_tp": "-1.0", "input_lra": "4.5", "input_thresh": "-28.0", "target_offset": "0.2"}'
        for rc, stderr, expected_ok in ((0, valid, True), (0, '{"input_i": "-inf"}', False), (0, "bad json", False), (1, valid, False)):
            with mock.patch("subprocess.run", return_value=mock.Mock(returncode=rc, stderr=stderr)):
                got = FfmpegSoundMixer._measure_loudnorm("ffmpeg", Path("raw.wav"), Loudness(-14.0, -1.5))
                self.assertEqual(got is not None, expected_ok)

    def test_fast_ebur128_measurement_and_linear_gain_filter(self):
        from unittest import mock
        from vidkit.core import Loudness
        eb_out = "Summary:\n  Integrated loudness:\n    I:         -18.4 LUFS\n"
        cases = (
            (0, eb_out, -18.4),
            (0, "Summary:\n    I: -70.0 LUFS", None),
            (0, "Summary:\n    I: -. LUFS", None),
            (0, "Summary:\n    I: 1.2.3 LUFS", None),
            (0, "no summary", None),
            (1, eb_out, None),
        )
        for rc, stderr, expected in cases:
            with mock.patch("subprocess.run", return_value=mock.Mock(returncode=rc, stderr=stderr)):
                self.assertEqual(FfmpegSoundMixer._measure_ebur128("ffmpeg", Path("raw.wav")), expected)
        flt = FfmpegSoundMixer._linear_gain_filter(Loudness(-14.0, -1.5), -18.4, 48000)
        self.assertEqual(
            flt,
            "volume=4.400dB,aresample=192000,alimiter=limit=0.8414:level=disabled:attack=5:release=50:latency=true,aresample=48000",
        )
        warns = []
        capped = FfmpegSoundMixer._linear_gain_filter(Loudness(-14.0, -1.5), -60.0, 48000, warns.append)
        self.assertTrue(capped.startswith("volume=24.000dB,"))
        self.assertEqual(len(warns), 1)

    def test_normalize_wav_fallbacks_and_on_warn(self):
        from unittest import mock
        from vidkit.core import Loudness
        loud = Loudness(-14.0, -1.5)
        valid_ln = {"input_i": "-18.2", "input_tp": "-1.0", "input_lra": "4.5", "input_thresh": "-28.0", "target_offset": "0.2"}
        # Case A: ebur128 fails -> 2-pass loudnorm fallback (no warning)
        warns_a = []
        with mock.patch.object(FfmpegSoundMixer, "_measure_ebur128", return_value=None), \
             mock.patch.object(FfmpegSoundMixer, "_measure_loudnorm", return_value=valid_ln), \
             mock.patch("subprocess.run", return_value=mock.Mock(returncode=0, stderr="")) as mrun:
            FfmpegSoundMixer.normalize_wav("ffmpeg", Path("raw.wav"), Path("out.wav"), loud, 48000, warns_a.append)
            af = mrun.call_args.args[0][mrun.call_args.args[0].index("-af") + 1]
            self.assertIn("linear=true", af)
            self.assertEqual(warns_a, [])
        # Case B: both fail -> 1-pass loudnorm fallback + warning
        warns_b = []
        with mock.patch.object(FfmpegSoundMixer, "_measure_ebur128", return_value=None), \
             mock.patch.object(FfmpegSoundMixer, "_measure_loudnorm", return_value=None), \
             mock.patch("subprocess.run", return_value=mock.Mock(returncode=0, stderr="")) as mrun:
            FfmpegSoundMixer.normalize_wav("ffmpeg", Path("raw.wav"), Path("out.wav"), loud, 48000, warns_b.append)
            af = mrun.call_args.args[0][mrun.call_args.args[0].index("-af") + 1]
            self.assertIn("loudnorm=I=-14", af)
            self.assertNotIn("linear=true", af)
            self.assertEqual(len(warns_b), 1)


class TestClipAndSpeed(unittest.TestCase):
    def graph(self, cue):
        cmd = FfmpegSoundMixer.command("ffmpeg", [cue], 5.0, Path("o.wav"))
        return cmd[cmd.index("-filter_complex") + 1]

    def test_a_clip_and_a_speed_become_atrim_and_atempo_before_the_gain_and_the_delay(self):
        """VK-25: a cue with clip 1.0 to 2.5 s and speed 1.5 gets `atrim` with a zeroed clock and `atempo=1.5` ahead of its `volume` and `adelay`; a plain cue gets neither."""
        graph = self.graph(SoundCue(Path("a.wav"), 1.0, -6.0, clip=(1.0, 2.5), speed=1.5))
        self.assertIn("atrim=start=1.000000:end=2.500000,asetpts=PTS-STARTPTS,atempo=1.5,volume=-6dB,adelay=1000|1000", graph)
        plain = self.graph(SoundCue(Path("a.wav"), 1.0, -6.0))
        self.assertNotIn("atrim", plain)
        self.assertNotIn("atempo", plain)

    def test_a_speed_or_a_clip_the_filters_cannot_do_is_refused(self):
        """VK-25: a speed outside 0.5 to 2.0 and a clip that ends before it starts are ValueErrors at construction."""
        for kw in ({"speed": 0.4}, {"speed": 2.1}, {"clip": (2.0, 1.0)}, {"clip": (-1.0, 1.0)}):
            with self.assertRaises(ValueError):
                SoundCue(Path("a.wav"), 0.0, **kw)


class TestTimedCues(unittest.TestCase):
    def test_a_cue_with_seconds_is_looped_cut_and_faded_in_that_order(self):
        """VK-64: a looped cue that plays for 12 s with fades of 1 and 2 s repeats the file, cuts it to 12 s, fades in over the first second and out over the last two,
        and only then sets the gain and the delay; a cue with no `seconds` gets none of these filters."""
        cue = SoundCue(Path("a.mp3"), 2.0, -6.0, loop=True, seconds=12.0, fade_in=1.0, fade_out=2.0)
        graph = FfmpegSoundMixer.command("ffmpeg", [cue], 20.0, Path("o.wav"))
        graph = graph[graph.index("-filter_complex") + 1]
        chain = "aloop=loop=-1:size=2147483647,atrim=duration=12,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=1,afade=t=out:st=10:d=2,volume=-6dB,adelay=2000|2000"
        self.assertIn(chain, graph)
        plain = FfmpegSoundMixer.command("ffmpeg", [SoundCue(Path("a.mp3"), 0.0)], 5.0, Path("o.wav"))
        self.assertNotIn("atrim", " ".join(plain))
        self.assertNotIn("afade", " ".join(plain))

    def test_wrong_times_and_fades_are_refused(self):
        """VK-64: no seconds, or fades longer than the cue, or a fade out without `seconds`, or a negative fade is a ValueError."""
        for kw in ({"seconds": 0.0}, {"seconds": 2.0, "fade_in": 1.5, "fade_out": 1.0}, {"fade_out": 1.0}, {"fade_in": 1.0}, {"seconds": 5.0, "fade_in": -1.0}):
            with self.subTest(kw):
                with self.assertRaises(ValueError):
                    SoundCue(Path("a.mp3"), 0.0, **kw)


class TestMusicDucking(unittest.TestCase):
    def test_bgm_ducks_under_the_voice_and_sfx_stays_plain(self):
        cues = [SoundCue(Path("voice.wav"), 0.0, 0.0, kind="voice"),
                SoundCue(Path("bed.mp3"), 0.0, -12.0, seconds=9.0, kind="bgm"),
                SoundCue(Path("bed2.mp3"), 9.0, -12.0, seconds=9.0, kind="bgm"),
                SoundCue(Path("hit.mp3"), 1.0, -20.0, kind="sfx")]
        cmd = FfmpegSoundMixer.command("ffmpeg", cues, 18.0, Path("o.wav"))
        graph = cmd[cmd.index("-filter_complex") + 1]
        self.assertIn("[v1]asplit=2[c1][control1]", graph)
        self.assertIn("[b2][b3]amix=inputs=2:normalize=0:duration=longest", graph)
        self.assertEqual(graph.count("sidechaincompress=threshold=0.03:ratio=3"), 1)
        self.assertIn("[bgm_bus][voice_sc]sidechaincompress", graph)
        self.assertIn("adelay=1000|1000[c4]", graph)  # sfx not ducked

    def test_all_voice_cues_drive_ducking_and_sidechain_is_padded(self):
        cues = [SoundCue(Path("first.wav"), 0.0, kind="voice"),
                SoundCue(Path("second.wav"), 4.0, kind="voice"),
                SoundCue(Path("bed.wav"), 0.0, kind="bgm")]
        cmd = FfmpegSoundMixer.command("ffmpeg", cues, 10.0, Path("o.wav"))
        graph = cmd[cmd.index("-filter_complex") + 1]
        self.assertIn("[v1]asplit=2[c1][control1]", graph)
        self.assertIn("[v2]asplit=2[c2][control2]", graph)
        self.assertIn("[control1][control2]amix=inputs=2:normalize=0:duration=longest", graph)
        self.assertIn("apad=whole_dur=10", graph)
        self.assertIn("[b3][voice_sc]sidechaincompress", graph)

    def test_ducked_background_uses_voice_only_as_control(self):
        cues = [SoundCue(Path("voice.wav"), 0.0, kind="voice"),
                SoundCue(Path("bed.wav"), 0.0, kind="bgm")]
        cmd = FfmpegSoundMixer.command("ffmpeg", cues, 8.0, Path("o.wav"), include_voice=False)
        graph = cmd[cmd.index("-filter_complex") + 1]
        self.assertIn("[c1]anullsink", graph)
        self.assertIn("[0:a][bgm_duck]amix=inputs=2", graph)
        self.assertIn("[b2][voice_sc]sidechaincompress", graph)

    def test_without_a_voice_cue_nothing_is_ducked(self):
        cues = [SoundCue(Path("bed.mp3"), 0.0, -12.0, seconds=9.0, kind="bgm")]
        graph = FfmpegSoundMixer.command("ffmpeg", cues, 9.0, Path("o.wav"))[-3]
        self.assertNotIn("sidechaincompress", graph)

    def test_an_unknown_kind_is_refused(self):
        with self.assertRaises(ValueError):
            SoundCue(Path("a.mp3"), 0.0, kind="music")
