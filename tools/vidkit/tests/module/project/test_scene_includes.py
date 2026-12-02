"""Module tests for `{"include": ...}` scene files and manifest hashing (D-178, VK-99)."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from vidkit.core import VidkitError
from vidkit.project.impl.json_build_manifest import JsonBuildManifest
from vidkit.project.impl.scene_file_reader import SceneFileReader
from vidkit.project.impl.system_clock import SystemClock
from vidkit.project.models.video_project import VideoProject

REPO = Path(__file__).resolve().parents[5]


class TestSceneIncludes(unittest.TestCase):
    """VK-99: verify `include` resolution, error reporting, and manifest hashing."""

    def test_split_and_unsplit_files_give_the_same_spec(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sc1 = {"name": "SC-1", "layers": [{"fx": "FX-07", "lines": {"$lang": {"en": ["Hi"], "vi": ["Chào"]}}}]}
            sc2 = {"name": "SC-2", "layers": [{"fx": "FX-01", "picture": "VA-01"}]}
            unsplit = root / "unsplit.json"
            unsplit.write_text(json.dumps({"pictures": {"VA-01": "a.png"}, "scenes": [sc1, sc2]}), encoding="utf-8")

            (root / "scenes").mkdir()
            (root / "scenes" / "SC-1.json").write_text(json.dumps(sc1), encoding="utf-8")
            (root / "scenes" / "SC-2.json").write_text(json.dumps([sc2]), encoding="utf-8")
            split = root / "split.json"
            split.write_text(json.dumps({"pictures": {"VA-01": "a.png"}, "scenes": [{"include": "scenes/SC-1.json"}, {"include": "scenes/SC-2.json"}]}), encoding="utf-8")

            reader = SceneFileReader()
            for lang in ("en", "vi"):
                self.assertEqual(reader.read(split, lang), reader.read(unsplit, lang))

    def test_errors_in_an_included_file_name_it(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "scenes").mkdir()
            child = root / "scenes" / "SC-2.json"
            child.write_text(json.dumps({"name": "SC-2", "layers": [{"fx": "FX-03", "dim": "bad"}]}), encoding="utf-8")
            main = root / "scenes.json"
            main.write_text(json.dumps({"pictures": {"VA-01": "a.png"}, "scenes": [{"include": "scenes/SC-2.json"}]}), encoding="utf-8")
            with self.assertRaises(VidkitError) as ctx:
                SceneFileReader().read(main, "en")
            self.assertIn("SC-2.json", str(ctx.exception))

    def test_bad_include_paths_are_refused_with_a_fix(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "scenes").mkdir()
            (root / "scenes" / "nested.json").write_text(json.dumps({"name": "SC-1", "include": "x.json"}), encoding="utf-8")
            cases = [
                {"include": "../escape.json"},
                {"include": "/abs.json"},
                {"include": "scenes/nested.json"},
                {"$lang": {"en": {"include": "scenes/nested.json"}}},
                {"include": "scenes/nested.json", "extra": 1},
            ]
            for entry in cases:
                main = root / "scenes.json"
                main.write_text(json.dumps({"pictures": {"VA-01": "a.png"}, "scenes": [entry]}), encoding="utf-8")
                with self.assertRaises(VidkitError) as ctx:
                    SceneFileReader().read(main, "en")
                self.assertTrue(ctx.exception.fix, str(entry))

    def test_manifest_hash_is_unchanged_without_includes(self):
        man = JsonBuildManifest(REPO, SystemClock())
        for path in sorted((REPO / "Docs" / "Niches").glob("**/produce/VP-*/scenes.json")):
            if '"include"' in path.read_text(encoding="utf-8"):
                continue  # a split project hashes its children too, so its digest differs on purpose (VK-99)
            self.assertEqual(man.scenes_digest(path), man._hash(path), path.name)

    def test_a_changed_or_missing_child_makes_the_manifest_stale_without_raising(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            proj_dir = root / "VP-1"
            (proj_dir / "scenes").mkdir(parents=True)
            for name in ("script.md", "voice.mp3", "subtitles.srt", "project.json"):
                (proj_dir / name).write_text("x", encoding="utf-8")
            child = proj_dir / "scenes" / "SC-1.json"
            child.write_text(json.dumps({"name": "SC-1", "layers": []}), encoding="utf-8")
            main = proj_dir / "scenes.json"
            main.write_text(json.dumps({"pictures": {}, "scenes": [{"include": "scenes/SC-1.json"}]}), encoding="utf-8")

            man = JsonBuildManifest(root, SystemClock())
            proj = VideoProject("VP-1", "v", "AMN-8", "en", 1080, 1920, 30, proj_dir, proj_dir / "script.md", proj_dir / "voice.mp3", proj_dir / "subtitles.srt", proj_dir / "images", proj_dir / "sounds", None, proj_dir / "build", scenes=main)
            h1 = man.scenes_digest(main)
            man_file = proj_dir / JsonBuildManifest.NAME
            man_file.write_text(json.dumps({
                "schema": 1, "project": "VP-1", "name": "v", "lang": "en", "built_at": "2026-11-29T00:00:00Z",
                "inputs": {k: {"file": f"VP-1/{k}", "sha256_12": h1 if k == "scenes" else man._hash(proj_dir / f)}
                           for k, f in (("script", "script.md"), ("voice", "voice.mp3"), ("subtitles", "subtitles.srt"), ("scenes", "scenes.json"), ("project", "project.json"))},
                "output": {"file_name": "v.mp4", "kept_in_repo": False, "size_bytes": 1, "duration_s": 1.0, "integrated_lufs": -14.0, "true_peak_db": -1.0, "sha256_12": "0" * 12},
            }), encoding="utf-8")
            self.assertEqual(man.check(proj), [])

            child.write_text(json.dumps({"name": "SC-1", "layers": [{"fx": "FX-01"}]}), encoding="utf-8")
            self.assertEqual([f.code for f in man.check(proj)], ["MANIFEST-STALE"])

            child.unlink()
            self.assertEqual([f.code for f in man.check(proj)], ["MANIFEST-STALE"])
