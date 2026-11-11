import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw

from vidkit.media import FfprobeProbe
from vidkit.project import main


class TestBuildClip(unittest.TestCase):
    def test_build_command_produces_expected_clip(self):
        """VK-03, VK-31 (part): the real command builds a 1080x1920, 30 fps, 2 s clip with one video and one audio stream, and a manifest."""
        d = Path(tempfile.mkdtemp())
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

    def test_build_stops_on_lint_failure(self):
        """An empty source stops the build before rendering (VK-16)."""
        d = Path(tempfile.mkdtemp())
        Image.new("RGB", (40, 30), (1, 2, 3)).save(d / "in.png")
        code = main(["build", "--image", str(d / "in.png"), "--caption", "x", "--source", " ", "--out", str(d / "out")])
        self.assertEqual(code, 1)
        self.assertFalse((d / "out" / "skeleton.mp4").exists())
