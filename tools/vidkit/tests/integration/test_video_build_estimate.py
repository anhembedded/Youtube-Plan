"""Integration tests for the run-time estimate of `video-build` on the sample project (D-191 3.7, VK-112)."""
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


class TestVideoBuildEstimate(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name) / "sample"
        shutil.copytree(SAMPLE, self.root, ignore=shutil.ignore_patterns("images", "clips", "build", "build-manifest.json", "__pycache__"))
        self.env = dict(os.environ, PYTHONPATH=str(KIT))
        subprocess.run([sys.executable, str(self.root / "prepare.py")], check=True, env=self.env, capture_output=True)
        self.proj = self.root / SAMPLE_PROJECT
        subprocess.run([sys.executable, "-m", "vidkit", "video-subtitles", str(self.proj), "--repo", str(self.root)], check=True, env=self.env, capture_output=True)

    def tearDown(self):
        self._tmp.cleanup()

    def _build(self, *args: str):
        r = subprocess.run([sys.executable, "-m", "vidkit", "video-build", str(self.proj), "--repo", str(self.root), "--quality", "preview", *args, "--json"],
                           env=self.env, capture_output=True, text=True)
        return r, json.loads(r.stdout)

    def _files(self) -> list[str]:
        return sorted(p.relative_to(self.root).as_posix() for p in self.root.rglob("*") if p.is_file() and "__pycache__" not in p.parts)

    def test_vk112_estimate_only_writes_no_file_and_gives_the_estimate_key(self):
        """VK-112: `--estimate-only` exits 0, writes nothing (not the history, not `build/`), and the `estimate` key has seconds, method `sample` and null parts that cannot be known."""
        before = self._files()
        r, data = self._build("--estimate-only")
        self.assertEqual((r.returncode, self._files()), (0, before), r.stderr[-400:])
        self.assertEqual(set(data["estimate"]), {"seconds", "method", "parts"})
        self.assertEqual(data["estimate"]["method"], "sample")
        self.assertGreater(data["estimate"]["seconds"], 0)
        self.assertIsNone(data["estimate"]["parts"]["motion render"])
        self.assertIsNone(data["estimate"]["parts"]["audio mix"])

    def test_vk112_a_build_leaves_a_history_line_and_the_next_estimate_comes_from_it(self):
        """VK-112: after a build `build/run-times.jsonl` has one line with the encoder really chosen (never `auto`), the frames and the phase names printed as `phase ...`; the next estimate has method `history`."""
        r, data = self._build()
        self.assertIn("estimate", data, r.stderr[-400:])     # the exit code is not the point here: the delivery row DL-3 may flag a build made without video-make
        lines = (self.proj / "build" / "run-times.jsonl").read_text(encoding="utf-8").splitlines()
        entry = json.loads(lines[-1])
        self.assertEqual(set(entry), {"quality", "workers", "encoder", "frames", "size", "phases"})
        self.assertNotEqual(entry["encoder"], "auto")
        self.assertTrue({"scene build", "lint", "audio mix", "render and encode", "file probe checks"} <= set(entry["phases"]))
        before = self._files()
        r, again = self._build("--estimate-only")
        self.assertEqual((again["estimate"]["method"], self._files()), ("history", before))
        total = sum(entry["phases"].values())
        self.assertAlmostEqual(again["estimate"]["seconds"], total, delta=total * 0.4 + 0.5)

    def test_vk112_video_make_estimate_only_skips_the_steps_that_write(self):
        """VK-112: `video-make --estimate-only` checks the inputs, makes no subtitles, reviews nothing, writes no file and gives the same `estimate` key."""
        before = self._files()
        r = subprocess.run([sys.executable, "-m", "vidkit", "video-make", str(self.proj), "--repo", str(self.root), "--quality", "preview", "--estimate-only", "--json"],
                           env=self.env, capture_output=True, text=True)
        data = json.loads(r.stdout)
        self.assertEqual(self._files(), before, r.stderr[-400:])
        self.assertEqual((r.returncode, data["estimate"]["method"]), (0, "sample"), r.stderr[-400:])
        self.assertFalse([m for m in data["messages"] if "step 4" in m["text"] or "step 5" in m["text"]])


if __name__ == "__main__":
    unittest.main()
