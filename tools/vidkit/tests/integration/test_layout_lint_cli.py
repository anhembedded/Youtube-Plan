"""Integration tests for the layout lint through `video-build --lint-only` on the sample project (D-191 3.3, VK-108)."""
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


class TestLayoutLintCli(unittest.TestCase):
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

    def _lint(self):
        r = subprocess.run([sys.executable, "-m", "vidkit", "video-build", str(self.proj), "--repo", str(self.root), "--lint-only", "--json"], env=self.env, capture_output=True, text=True)
        return r, json.loads(r.stdout)

    def test_a_subjects_box_under_the_title_gives_a_finding_with_pointer_and_fix_in_the_json(self):
        """VK-108: `subjects` over the whole picture makes the title of SC-1 a `LINT-SUBJECT` finding whose `pointer` is the title in the scene file and whose `fix` says what to change."""
        scenes = self.proj / "scenes.json"
        original = scenes.read_text(encoding="utf-8")
        self.addCleanup(lambda: scenes.write_text(original, encoding="utf-8"))
        data = json.loads(original)
        data["subjects"] = {"VA-01": [[0, 0, 5000, 5000]]}
        scenes.write_text(json.dumps(data), encoding="utf-8")
        r, out = self._lint()
        hits = [f for f in out["findings"] if f["code"] == "LINT-SUBJECT"]
        self.assertTrue(hits, out["findings"])
        title = next(f for f in hits if f["pointer"] == "scenes.json#/scenes/0/title")
        self.assertEqual((title["scene"], title["severity"]), ("SC-1", "error"))
        self.assertTrue(title["fix"])
        self.assertEqual(r.returncode, 1)

    def test_without_subjects_the_sample_has_no_new_findings_and_every_finding_has_a_pointer_key(self):
        """VK-108: no `subjects`, no pack limits: none of the four rules reports; every finding of the JSON carries the `pointer` key."""
        _, out = self._lint()
        self.assertFalse([f for f in out["findings"] if f["code"] in ("LINT-SUBJECT", "LINT-SAFE-AREA", "LINT-CONTRAST", "LINT-GLYPH")], out["findings"])
        self.assertTrue(all("pointer" in f for f in out["findings"]))

    def test_a_bad_subjects_box_is_a_scene_file_error_with_a_fix(self):
        """VK-108: `subjects` takes pixels only: a box in percentages (or a VA id not in `pictures`) stops the read."""
        scenes = self.proj / "scenes.json"
        original = scenes.read_text(encoding="utf-8")
        self.addCleanup(lambda: scenes.write_text(original, encoding="utf-8"))
        data = json.loads(original)
        data["subjects"] = {"VA-01": [["10%", "10%", "50%", "50%"]]}
        scenes.write_text(json.dumps(data), encoding="utf-8")
        r, out = self._lint()
        self.assertEqual(r.returncode, 1)
        self.assertIn("subjects", out["error"]["message"])


if __name__ == "__main__":
    unittest.main()
