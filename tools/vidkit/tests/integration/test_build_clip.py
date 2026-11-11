import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw

from vidkit.core import Composition
from vidkit.media import FfmpegEncoder, FfprobeProbe, MediaError
from vidkit.project import main


class TestBuildClip(unittest.TestCase):
    def test_build_command_produces_expected_clip(self):
        """VK-03, VK-31 (part): the real command builds a 1080x1920, 30 fps, 2 s clip with one video and one audio stream, and a manifest."""
        with tempfile.TemporaryDirectory() as tmp:
            self._check_real_build(Path(tmp))

    def _check_real_build(self, d):
        img = Image.new("RGB", (1600, 1200), (143, 140, 142))
        ImageDraw.Draw(img).rectangle((300, 500, 1300, 700), fill=(60, 70, 60))
        img.save(d / "in.png")
        code = main(["build", "--image", str(d / "in.png"), "--caption", "Short sword", "--source", "The Met", "--out", str(d / "out")])
        self.assertEqual(code, 0)
        facts = FfprobeProbe().facts(d / "out" / "skeleton.mp4")
        self.assertEqual((facts.width, facts.height, facts.video_streams, facts.audio_streams), (1080, 1920, 1, 1))
        self.assertAlmostEqual(facts.fps, 30.0, places=2)
        self.assertLessEqual(abs(facts.duration - 2.0), 1 / 30)
        manifest = json.loads((d / "out" / "build-manifest.json").read_text())
        self.assertEqual(manifest["schema"], 1)
        self.assertEqual(manifest["output"]["file_name"], "skeleton.mp4")
        self.assertEqual(len(manifest["output"]["sha256_12"]), 12)

    def test_real_encoder_failure_is_a_media_error_naming_the_file(self):
        """VK-42: ffmpeg given an audio file that does not exist fails with a MediaError, not a traceback."""
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(MediaError) as cm:
                FfmpegEncoder().encode(iter([b"\x00" * (2 * 2 * 3)]), Composition(2, 2, 30, 1.0), Path(tmp) / "nope.wav", Path(tmp) / "o.mp4")
        self.assertIn("o.mp4", str(cm.exception))
