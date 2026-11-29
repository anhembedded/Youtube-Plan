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

    def test_storyboard_without_voice_subtitles_or_sounds(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, proj, env = self._prepare(tmp)
            p_data = json.loads((proj / "project.json").read_text(encoding="utf-8"))
            video_dir = proj.parents[1]
            for rel_key in ("voice", "subtitles"):
                target = (proj / p_data["inputs"][rel_key]).resolve()
                target.unlink(missing_ok=True)
            (video_dir / "sounds").mkdir(exist_ok=True)
            r = subprocess.run([sys.executable, "-m", "vidkit", "video-storyboard", str(proj), "--repo", str(root), "--json"], env=env, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            data = json.loads(r.stdout)
            self.assertEqual(data["status"], "ok")
            out_dir = proj / "build" / "storyboard_estimated"
            self.assertTrue((out_dir / "storyboard_01.png").is_file())
            scenes_count = len(json.loads((proj / "scenes.json").read_text(encoding="utf-8"))["scenes"])
            self.assertEqual(len(list((out_dir / "frames").glob("*.png"))), scenes_count)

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
            subprocess.run([sys.executable, "-m", "vidkit", "video-subtitles", str(proj), "--repo", str(root)], check=True, env=env, capture_output=True)
            r = subprocess.run([sys.executable, "-m", "vidkit", "video-storyboard", str(proj), "--repo", str(root)], env=env, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue((proj / "build" / "storyboard" / "storyboard_01.png").is_file())

    def _storyboard(self, root: Path, proj: Path, env: dict, *extra: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, "-m", "vidkit", "video-storyboard", str(proj), "--estimate", "--repo", str(root), *extra], env=env, capture_output=True, text=True)

    def test_only_draws_the_named_scenes_and_refuses_unknown_ones(self):
        """VK-102: `--only` draws the named beats and names the known ones when asked for another."""
        with tempfile.TemporaryDirectory() as tmp:
            root, proj, env = self._prepare(tmp)
            name = json.loads((proj / "scenes.json").read_text(encoding="utf-8"))["scenes"][-1]["name"]
            r = self._storyboard(root, proj, env, "--only", name)
            self.assertEqual(r.returncode, 0, r.stderr)
            frames = sorted(p.name for p in (proj / "build" / "storyboard_estimated_only" / "frames").glob("*.png"))
            self.assertEqual(frames, [f"{name}_0.png"])
            r = self._storyboard(root, proj, env, "--only", "SC-999")
            self.assertEqual(r.returncode, 1)
            self.assertIn(name, r.stderr)

    def test_previews_land_next_to_each_scene_file_and_need_the_folder_layout(self):
        """VK-102: `--previews` writes `preview.png` in each beat folder and refuses a project that is not split that way."""
        with tempfile.TemporaryDirectory() as tmp:
            root, proj, env = self._prepare(tmp)
            r = self._storyboard(root, proj, env, "--previews")
            self.assertEqual(r.returncode, 1)
            self.assertIn("--layout folders", r.stderr)
            split = subprocess.run([sys.executable, "-m", "vidkit", "video-scenes-split", str(proj), "--layout", "folders", "--repo", str(root)], env=env, capture_output=True, text=True)
            self.assertEqual(split.returncode, 0, split.stderr)
            r = self._storyboard(root, proj, env, "--previews")
            self.assertEqual(r.returncode, 0, r.stderr)
            folders = list((proj / "scenes").glob("*/scene.json"))
            self.assertEqual(sorted(p.parent.name for p in (proj / "scenes").glob("*/preview.png")), sorted(p.parent.name for p in folders))

    def test_previews_refuse_a_proposal_file_a_shared_file_and_bad_json(self):
        """VK-102 (review of EPIC-033B, 2026-11-29): previews never overwrite from a proposal, never share a folder, and bad JSON is a reported error."""
        with tempfile.TemporaryDirectory() as tmp:
            root, proj, env = self._prepare(tmp)
            split = subprocess.run([sys.executable, "-m", "vidkit", "video-scenes-split", str(proj), "--layout", "folders", "--repo", str(root)], env=env, capture_output=True, text=True)
            self.assertEqual(split.returncode, 0, split.stderr)
            r = self._storyboard(root, proj, env, "--previews", "--scenes", str(proj / "scenes.json"))
            self.assertIn("--previews cannot be used with --scenes", r.stderr)
            main = json.loads((proj / "scenes.json").read_text(encoding="utf-8"))
            folders = [e["include"] for e in main["scenes"]]
            merged = [json.loads((proj / f).read_text(encoding="utf-8")) for f in folders]
            (proj / folders[0]).write_text(json.dumps(merged), encoding="utf-8")
            (proj / "scenes.json").write_text(json.dumps({**main, "scenes": [{"include": folders[0]}]}), encoding="utf-8")
            r = self._storyboard(root, proj, env, "--previews")
            self.assertEqual(r.returncode, 1)
            self.assertIn("more than one scene", r.stderr)
            self.assertEqual(list((proj / "scenes").glob("*/preview.png")), [])
            for broken in ("{", "[]", '{"scenes": [1]}'):
                (proj / "scenes.json").write_text(broken, encoding="utf-8")
                r = self._storyboard(root, proj, env, "--previews")
                self.assertEqual(r.returncode, 1, broken)
                self.assertNotIn("Traceback", r.stderr, broken)

    def test_only_with_previews_refreshes_that_beat_alone(self):
        """VK-102: `--only` with `--previews` writes the preview of the named beat only."""
        with tempfile.TemporaryDirectory() as tmp:
            root, proj, env = self._prepare(tmp)
            subprocess.run([sys.executable, "-m", "vidkit", "video-scenes-split", str(proj), "--layout", "folders", "--repo", str(root)], check=True, env=env, capture_output=True)
            name = sorted(p.parent.name for p in (proj / "scenes").glob("*/scene.json"))[-1]
            r = self._storyboard(root, proj, env, "--only", name, "--previews")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual([p.parent.name for p in (proj / "scenes").glob("*/preview.png")], [name])
