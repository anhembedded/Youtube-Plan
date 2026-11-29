"""Integration tests for `--scenes` override on `video-frame` and `video-storyboard` (D-180, VK-101)."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

KIT = Path(__file__).resolve().parents[2]
SAMPLE = KIT / "examples" / "sample-video"
SAMPLE_PROJECT = Path("Docs") / "Niches" / "DEMO_Sample" / "Videos" / "hello-object-2026" / "produce" / "VP-901_en"


class TestVideoFrameScenesOverride(unittest.TestCase):
    """VK-101: verify `--scenes` reads an alternate scene file without changing default output."""

    def _prepare(self, tmp: str) -> tuple[Path, Path, dict[str, str]]:
        root = Path(tmp) / "sample"
        shutil.copytree(SAMPLE, root, ignore=shutil.ignore_patterns("images", "clips", "build", "build-manifest.json", "__pycache__"))
        env = dict(os.environ, PYTHONPATH=str(KIT))
        subprocess.run([sys.executable, str(root / "prepare.py")], check=True, env=env, capture_output=True)
        proj = root / SAMPLE_PROJECT
        subprocess.run([sys.executable, "-m", "vidkit", "video-subtitles", str(proj), "--repo", str(root)], check=True, env=env, capture_output=True)
        return root, proj, env

    def test_frame_without_scenes_is_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, proj, env = self._prepare(tmp)
            out1, out2 = Path(tmp) / "o1", Path(tmp) / "o2"
            subprocess.run([sys.executable, "-m", "vidkit", "video-frame", str(proj), "--at", "1.0", "--out", str(out1), "--repo", str(root)], check=True, env=env, capture_output=True)
            subprocess.run([sys.executable, "-m", "vidkit", "video-frame", str(proj), "--scenes", str(proj / "scenes.json"), "--at", "1.0", "--out", str(out2), "--repo", str(root)], check=True, env=env, capture_output=True)
            self.assertEqual((out1 / "t0001.000.png").read_bytes(), (out2 / "t0001.000.png").read_bytes())

    def test_frame_reads_the_scene_file_given(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, proj, env = self._prepare(tmp)
            out1, out2 = Path(tmp) / "o1", Path(tmp) / "o2"
            subprocess.run([sys.executable, "-m", "vidkit", "video-frame", str(proj), "--at", "1.0", "--out", str(out1), "--repo", str(root)], check=True, env=env, capture_output=True)
            alt = proj / "scenes_alt.json"
            data = json.loads((proj / "scenes.json").read_text(encoding="utf-8"))
            data["scenes"][0]["title"] = {"text": "ALT TITLE OVERRIDE", "at": 0.0, "until": 5.0}
            alt.write_text(json.dumps(data, indent=2), encoding="utf-8")
            subprocess.run([sys.executable, "-m", "vidkit", "video-frame", str(proj), "--scenes", str(alt), "--at", "1.0", "--out", str(out2), "--repo", str(root)], check=True, env=env, capture_output=True)
            self.assertNotEqual((out1 / "t0001.000.png").read_bytes(), (out2 / "t0001.000.png").read_bytes())

    def test_missing_scene_file_is_an_error_with_a_fix(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, proj, env = self._prepare(tmp)
            r = subprocess.run([sys.executable, "-m", "vidkit", "video-frame", str(proj), "--scenes", str(proj / "nope.json"), "--at", "1.0", "--repo", str(root), "--json"], env=env, capture_output=True, text=True)
            self.assertEqual(r.returncode, 1)
            data = json.loads(r.stdout)
            self.assertEqual(data["status"], "error")
            self.assertTrue(data["error"]["fix"])
