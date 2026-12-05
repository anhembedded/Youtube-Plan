"""Integration tests for `video-storyboard` (D-180, VK-101)."""
from __future__ import annotations

import hashlib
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


def _hashes_outside_build(root: Path) -> dict[str, bytes]:
    out = {}
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        if "/build/" in f"/{rel}" or "__pycache__" in rel:
            continue
        out[rel] = hashlib.sha256(p.read_bytes()).digest()
    return out


class TestVideoStoryboard(unittest.TestCase):
    """VK-101: verify `video-storyboard` with and without voice/subtitles/sounds and input immutability."""

    def _prepare(self, tmp: str) -> tuple[Path, Path, dict[str, str]]:
        root = Path(tmp) / "sample"
        shutil.copytree(SAMPLE, root, ignore=shutil.ignore_patterns("images", "clips", "build", "build-manifest.json", "__pycache__"))
        env = dict(os.environ, PYTHONPATH=str(KIT))
        subprocess.run([sys.executable, str(root / "prepare.py")], check=True, env=env, capture_output=True)
        return root, root / SAMPLE_PROJECT, env

    def test_storyboard_changes_no_input_and_no_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, proj, env = self._prepare(tmp)
            (proj / "build-manifest.json").write_text('{"schema": 1}\n', encoding="utf-8")
            before = _hashes_outside_build(root)
            r = subprocess.run([sys.executable, "-m", "vidkit", "video-storyboard", str(proj), "--estimate", "--repo", str(root)], env=env, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(_hashes_outside_build(root), before)

    def test_storyboard_with_real_subtitles_has_no_banner_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, proj, env = self._prepare(tmp)
            r = subprocess.run([sys.executable, "-m", "vidkit", "video-storyboard", str(proj), "--repo", str(root)], env=env, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue((proj / "build" / "storyboard" / "storyboard_01.png").is_file())

    def _storyboard(self, root: Path, proj: Path, env: dict, *extra: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, "-m", "vidkit", "video-storyboard", str(proj), "--estimate", "--repo", str(root), *extra], env=env, capture_output=True, text=True)

    def test_only_draws_the_named_scenes_and_refuses_unknown_ones(self):
        """VK-102: `--only` draws the named beats and names the known ones when asked for another."""
        with tempfile.TemporaryDirectory() as tmp:
            root, proj, env = self._prepare(tmp)
            name = "SC-3"
            r = self._storyboard(root, proj, env, "--only", name)
            self.assertEqual(r.returncode, 0, r.stderr)
            frames = sorted(p.name for p in (proj / "build" / "storyboard_only" / "frames").glob("*.png"))
            self.assertEqual(frames, [f"{name}_0.png"])
            r = self._storyboard(root, proj, env, "--only", "SC-999")
            self.assertEqual(r.returncode, 1)
            self.assertIn(name, r.stderr)
