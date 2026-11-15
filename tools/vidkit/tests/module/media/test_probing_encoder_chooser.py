import unittest
from unittest import mock

from vidkit.media import MediaError, ProbingEncoderChooser


class TestProbingEncoderChooser(unittest.TestCase):
    def test_cpu_choice_returns_libx264_without_probing(self):
        """VK-03, EPIC-014D: choosing cpu always gives libx264 without probing hardware."""
        chooser = ProbingEncoderChooser()
        with mock.patch.object(chooser, "_probe") as probe:
            codec = chooser.choose("cpu")
            self.assertEqual(codec, "libx264")
            probe.assert_not_called()

    def test_auto_choice_picks_first_working_hardware_codec(self):
        """EPIC-014D: auto probes nvenc, amf, qsv in order and picks the first that works."""
        chooser = ProbingEncoderChooser()
        with mock.patch.object(chooser, "_probe", side_effect=lambda c: c == "h264_nvenc") as probe:
            codec = chooser.choose("auto")
            self.assertEqual(codec, "h264_nvenc")
            probe.assert_called_once_with("h264_nvenc")

    def test_auto_choice_falls_back_to_libx264_when_no_hardware_works(self):
        """EPIC-014D: on a system with no working GPU, auto safely falls back to libx264 without error."""
        chooser = ProbingEncoderChooser()
        with mock.patch.object(chooser, "_probe", return_value=False):
            codec = chooser.choose("auto")
            self.assertEqual(codec, "libx264")

    def test_explicit_hardware_choice_raises_media_error_if_unavailable(self):
        """VK-42, EPIC-014D: if an explicit hardware encoder is chosen but fails probe, a helpful MediaError is raised."""
        chooser = ProbingEncoderChooser()
        with mock.patch.object(chooser, "_probe", return_value=False):
            with self.assertRaises(MediaError) as ctx:
                chooser.choose("amf")
            self.assertIn("amf", str(ctx.exception))
            self.assertIn("--encoder auto", str(ctx.exception))

    def test_explicit_hardware_choice_returns_codec_when_working(self):
        """EPIC-014D: explicit hardware encoder works when probe succeeds."""
        chooser = ProbingEncoderChooser()
        with mock.patch.object(chooser, "_probe", return_value=True):
            codec = chooser.choose("nvenc")
            self.assertEqual(codec, "h264_nvenc")

    def test_probe_results_are_cached_per_instance(self):
        """EPIC-014D: encoder probe runs only once per codec for a chooser instance."""
        chooser = ProbingEncoderChooser()
        with mock.patch.object(chooser, "_probe", return_value=True) as probe:
            c1 = chooser.choose("nvenc")
            c2 = chooser.choose("nvenc")
            self.assertEqual((c1, c2), ("h264_nvenc", "h264_nvenc"))
            self.assertEqual(probe.call_count, 1)

    def test_invalid_encoder_choice_raises_value_error(self):
        chooser = ProbingEncoderChooser()
        with self.assertRaises(ValueError):
            chooser.choose("invalid_codec")
