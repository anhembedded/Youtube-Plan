"""Tests for `FfmpegDucker` (VK-121) and `FfmpegFootageFilter` (VK-122)."""
import unittest
from pathlib import Path

from vidkit.core import VidkitError
from vidkit.media import FfmpegDucker, FfmpegFootageFilter


class TestVk121To122MediaAiFirst(unittest.TestCase):
    def test_vk121_ducker_validation(self):
        """VK-121: FfmpegDucker rejects invalid parameters and missing files with VidkitError."""
        with self.assertRaises(VidkitError):
            FfmpegDucker().duck(Path("v.wav"), Path("m.wav"), Path("o.wav"), attack_ms=0.0)
        with self.assertRaises(VidkitError):
            FfmpegDucker().duck(Path("missing_v.wav"), Path("missing_m.wav"), Path("o.wav"))

    def test_vk122_footage_filter_fit_speed_and_validation(self):
        """VK-122: FfmpegFootageFilter computes positive speed multiplier and validates inputs."""
        f = FfmpegFootageFilter()
        self.assertEqual(f.fit_speed(10.0, 5.0), 2.0)
        with self.assertRaises(VidkitError):
            f.process(Path("missing.mp4"), Path("out.mp4"), speed=-1.0)
