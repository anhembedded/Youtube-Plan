"""Integration tests for `video-sound` and the stretch measures of `FfmpegMeter` on real audio (D-191 3.5, VK-110)."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from vidkit.media import FfmpegMeter

KIT = Path(__file__).resolve().parents[2]
SAMPLE = KIT / "examples" / "sample-video"
SAMPLE_PROJECT = Path("Docs") / "Niches" / "DEMO_Sample" / "Videos" / "hello-object-2026" / "produce" / "VP-901_en"


@unittest.skipUnless(shutil.which("ffmpeg"), "ffmpeg is not installed")
class TestMeterBetween(unittest.TestCase):
    def test_a_tone_then_silence_is_measured_by_stretch(self):
        """VK-110: 2 s of a tone then 2 s of zeros: the mean volume of the first stretch is a real level, of the second `None`; the loudness of the tone stretch is read and the silent one is at the floor of the meter."""
        with tempfile.TemporaryDirectory() as tmp:
            wav = Path(tmp) / "t.wav"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "sine=frequency=440:duration=2", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-filter_complex",
                            "[0:a][1:a]concat=n=2:v=0:a=1[o]", "-map", "[o]", "-t", "4", wav.as_posix()], check=True)
            meter = FfmpegMeter()
            tone, quiet = meter.mean_between(wav, 0.0, 1.5), meter.mean_between(wav, 2.2, 3.8)
            self.assertIsNotNone(tone)
            self.assertLess(tone, 0.0)
            self.assertGreater(tone, -40.0)
            self.assertIsNone(quiet)
            self.assertIsNotNone(meter.levels_between(wav, 0.0, 1.5).integrated)
            self.assertLessEqual(meter.levels_between(wav, 2.2, 3.8).integrated, -60.0)      # ebur128 reads -70 LUFS for zeros


class TestVideoSoundCli(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.root = Path(cls._tmp.name) / "sample"
        shutil.copytree(SAMPLE, cls.root, ignore=shutil.ignore_patterns("images", "clips", "build", "build-manifest.json", "__pycache__"))
        cls.env = dict(os.environ, PYTHONPATH=str(KIT))
        subprocess.run([sys.executable, str(cls.root / "prepare.py")], check=True, env=cls.env, capture_output=True)
        cls.proj = cls.root / SAMPLE_PROJECT
        subprocess.run([sys.executable, "-m", "vidkit", "video-subtitles", str(cls.proj), "--repo", str(cls.root)], check=True, env=cls.env, capture_output=True)

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    @unittest.skipUnless(shutil.which("ffmpeg"), "ffmpeg is not installed")
    def test_the_sample_gives_a_row_for_each_scene_three_mixes_and_touches_no_video_or_manifest(self):
        """VK-110: `video-sound --json` on the sample: a `sound` row for each scene, the whole-video loudness equal (within 1 LU) to what ffmpeg reads from the full mix written, the mixes under `build/sound/`, and
        no video or `build-manifest.json`."""
        r = subprocess.run([sys.executable, "-m", "vidkit", "video-sound", str(self.proj), "--repo", str(self.root), "--json"], env=self.env, capture_output=True, text=True)
        data = json.loads(r.stdout)
        self.assertEqual(r.returncode, 0, data["error"])
        self.assertEqual([s["scene"] for s in data["sound"]["scenes"]], ["SC-1", "SC-2", "SC-3"])
        self.assertTrue(all(c["kind"] == "voice" for s in data["sound"]["scenes"] for c in s["cues"]))
        kinds = {o["kind"]: Path(o["path"]) for o in data["outputs"]}
        self.assertTrue(kinds["sound-full"].is_file() and kinds["sound-voice"].is_file())
        self.assertNotIn("sound-music", kinds)                      # no music cue: no music mix
        self.assertEqual(kinds["sound-full"].parent.name, "sound")
        self.assertEqual(list(self.proj.glob("build/*.mkv")), [])
        self.assertFalse((self.proj / "build-manifest.json").exists())
        alone = FfmpegMeter().levels(kinds["sound-full"])
        self.assertLess(abs(alone.integrated - data["sound"]["whole"]["lufs"]), 1.0)

    def test_the_text_table_has_one_line_for_each_scene(self):
        """VK-110: without `--json` the table is lines of text with the scene names and the whole video."""
        r = subprocess.run([sys.executable, "-m", "vidkit", "video-sound", str(self.proj), "--repo", str(self.root)], env=self.env, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        text = r.stdout + r.stderr
        self.assertTrue(all(name in text for name in ("SC-1", "SC-2", "SC-3", "whole video")))


if __name__ == "__main__":
    unittest.main()
