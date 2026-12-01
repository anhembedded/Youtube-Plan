"""Integration tests for `video-doctor` on this machine (D-191 3.6, VK-111)."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

KIT = Path(__file__).resolve().parents[2]
SAMPLE = KIT / "examples" / "sample-video"
SAMPLE_PROJECT = SAMPLE / "Docs" / "Niches" / "DEMO_Sample" / "Videos" / "hello-object-2026" / "produce" / "VP-901_en"


class TestVideoDoctorCli(unittest.TestCase):
    def _run(self, *args: str):
        r = subprocess.run([sys.executable, "-m", "vidkit", "video-doctor", *args, "--json"], env=dict(os.environ, PYTHONPATH=str(KIT)), capture_output=True, text=True, cwd=KIT)
        return r, json.loads(r.stdout)

    def test_the_real_machine_gives_one_row_for_each_thing_and_an_exit_code_that_follows_the_flags(self):
        """VK-111: `ENV-1` to `ENV-11` with a verdict each; Python and Pillow are there (this is running on them); exit 1 exactly when a row is `FLAG`."""
        r, data = self._run()
        rows = {row["id"]: row for row in data["rows"]}
        self.assertEqual(sorted(rows, key=lambda k: int(k[4:])), [f"ENV-{n}" for n in range(1, 12)])
        self.assertEqual((rows["ENV-1"]["verdict"], rows["ENV-2"]["verdict"]), ("PASS", "PASS"))
        self.assertTrue(all(row["verdict"] in ("PASS", "FLAG", "INFO") for row in rows.values()))
        self.assertTrue(all("missing" in row["value"] for row in rows.values() if row["verdict"] == "FLAG"))
        self.assertEqual(r.returncode, 1 if any(row["verdict"] == "FLAG" for row in rows.values()) else 0)

    def test_with_a_project_the_pack_fonts_are_a_twelfth_row(self):
        """VK-111: `--project` adds `ENV-12` for the niche pack of the project."""
        sample = SAMPLE_PROJECT
        if not sample.is_dir():
            self.skipTest("the sample project is not prepared")
        _, data = self._run("--project", str(sample), "--repo", str(SAMPLE))
        self.assertIn("ENV-12", {row["id"] for row in data["rows"]})


if __name__ == "__main__":
    unittest.main()
