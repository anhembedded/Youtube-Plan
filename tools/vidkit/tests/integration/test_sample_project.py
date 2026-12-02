import contextlib
import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from vidkit.project import main

KIT = Path(__file__).resolve().parents[2]
SAMPLE = KIT / "examples" / "sample-video"
PROJECT = Path("Docs") / "Niches" / "DEMO_Sample" / "Videos" / "hello-object-2026" / "produce" / "VP-901_en"


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        code = main(list(argv))
    return code, out.getvalue()


class TestSampleProject(unittest.TestCase):
    def test_the_guide_sample_builds_from_nothing_to_a_checked_video_with_a_manifest(self):
        """VK-30, VK-31, VK-94 (the guide, `docs/TUTORIAL.md`): a copy of the sample project, with the inputs made by `prepare.py`, passes `video-check` once the subtitles are made,
        builds with `video-make` (every review row PASS or INFO, exit 0), writes its manifest, is complete again afterwards, and a second `video-make` keeps the subtitles."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "sample"
            shutil.copytree(SAMPLE, root, ignore=shutil.ignore_patterns("images", "clips", "build", "build-manifest.json", "__pycache__"))
            env = dict(os.environ, PYTHONPATH=str(KIT))
            subprocess.run([sys.executable, str(root / "prepare.py")], check=True, env=env, capture_output=True)
            project = str(root / PROJECT)
            self.assertEqual(run("video-check", project, "--repo", str(root))[0], 1)               # the subtitles are not made yet
            code, out = run("video-subtitles", project, "--repo", str(root))
            self.assertEqual(code, 0, out)
            self.assertEqual(run("video-check", project, "--repo", str(root))[0], 0)
            code, out = run("video-make", project, "--repo", str(root), "--no-sheets")
            self.assertEqual(code, 0, out)
            self.assertNotIn("| FLAG |", out)
            self.assertTrue((root / PROJECT / "build-manifest.json").is_file())
            self.assertTrue((root / PROJECT / "build" / "hello-object-2026.mkv").is_file())
            self.assertEqual(run("video-check", project, "--repo", str(root))[0], 0)
            self.assertIn("subtitles are kept", run("video-make", project, "--repo", str(root), "--no-sheets")[1])
            folder, build = root / PROJECT, root / PROJECT / "build"
            delivery = (folder / "build-manifest.json", build / "hello-object-2026.mkv", build / "hello-object-2026_CC_youtube.srt")
            before = [path.read_bytes() for path in delivery]
            code, out = run("video-make", project, "--repo", str(root), "--no-sheets", "--quality", "preview")       # VK-94
            self.assertIn("matches its composition", out)
            self.assertIn("10 fps", out)
            self.assertTrue((build / "hello-object-2026_preview.mkv").is_file())
            self.assertEqual(run("video-scene", project, "SC-1", "--repo", str(root), "--quality", "preview")[0], 0)
            self.assertTrue((build / "scenes" / "hello-object-2026_SC-1_preview.mkv").is_file())
            self.assertEqual([path.read_bytes() for path in delivery], before)
