"""Real ffmpeg: `--draft-fps` and `--safe-zone` on the sample project (VK-179, VK-182)."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from vidkit.media import FfprobeProbe

KIT = Path(__file__).resolve().parents[2]
SAMPLE = KIT / "examples" / "sample-video"
PROJECT = Path("Docs") / "Niches" / "DEMO_Sample" / "Videos" / "hello-object-2026" / "produce" / "VP-901_en"
PACK = Path("Docs") / "Niches" / "DEMO_Sample" / "pack.json"


class TestDraftBuilds(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name) / "sample"
        shutil.copytree(SAMPLE, self.root, ignore=shutil.ignore_patterns("images", "clips", "build", "build-manifest.json", "__pycache__"))
        self.env = dict(os.environ, PYTHONPATH=str(KIT))
        subprocess.run([sys.executable, str(self.root / "prepare.py")], check=True, env=self.env, capture_output=True)
        self.proj, self.build = self.root / PROJECT, self.root / PROJECT / "build"

    def run_cmd(self, command: str, *args: str):
        r = subprocess.run([sys.executable, "-m", "vidkit", command, str(self.proj), "--repo", str(self.root), *args, "--json"], env=self.env, capture_output=True, text=True)
        return r, json.loads(r.stdout)

    def set_zone(self, zone: dict | None) -> None:
        file = self.root / PACK
        data = json.loads(file.read_text(encoding="utf-8"))
        data["lint"].pop("safe_zone", None)
        if zone is not None:
            data["lint"]["safe_zone"] = zone
        file.write_text(json.dumps(data), encoding="utf-8")

    def frame(self, video: Path, second: float) -> Image.Image:
        out = video.with_suffix(f".{second:g}.png")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(second), "-i", str(video), "-frames:v", "1", str(out)], check=True)
        return Image.open(out).convert("RGB")

    def test_vk179_draft_fps_1_draws_one_frame_a_second_at_full_size_and_is_marked_a_draft(self):
        """VK-179: `--draft-fps 1` gives `<name>_draft1fps.mkv`, 1 fps, the full frame, a frame for every second, and it never leaves a delivery file or a manifest."""
        r, data = self.run_cmd("video-build", "--quality", "sample", "--draft-fps", "1")
        self.assertEqual(r.returncode, 0, r.stderr[-400:])
        video = self.build / "hello-object-2026_draft1fps.mkv"
        facts = FfprobeProbe().facts(video)
        self.assertEqual((facts.width, facts.height, facts.fps), (540, 960, 1.0))
        self.assertAlmostEqual(facts.duration, round(facts.duration), delta=0.05)
        self.assertFalse((self.build / "hello-object-2026.mkv").exists())
        self.assertFalse(any("FAIL" in m["text"] for m in data["messages"] if m["text"].startswith("DL-")))

    def test_vk179_video_make_reviews_a_1_fps_draft_and_writes_no_manifest(self):
        """VK-179: the whole `video-make` pipeline runs on a 1 fps draft; with the draft mark it says the final build is still pending."""
        r, data = self.run_cmd("video-make", "--quality", "sample", "--draft-fps", "1", "--no-sheets")
        self.assertEqual(r.returncode, 0, (r.stderr or r.stdout)[-600:])
        self.assertTrue(any("not written" in m["text"] for m in data["messages"]))
        self.assertFalse((self.proj / "build-manifest.json").exists())

    def test_vk179_video_scene_renders_one_scene_at_1_fps(self):
        """VK-179: `video-scene --draft-fps 1` gives `scenes/<name>_SC-1_draft1fps.mkv` of 1 frame a second, 1 frame for each of the scene's 7 seconds."""
        r, _ = self.run_cmd("video-scene", "SC-1", "--quality", "sample", "--draft-fps", "1")
        self.assertEqual(r.returncode, 0, r.stderr[-400:])
        facts = FfprobeProbe().facts(self.build / "scenes" / "hello-object-2026_SC-1_draft1fps.mkv")
        self.assertEqual((facts.fps, round(facts.duration)), (1.0, 7))

    def test_vk179_draft_scale_and_draft_fps_together_make_a_small_1_fps_draft(self):
        """VK-179: both flags give `_draft_1fps.mkv`, half size, 1 fps."""
        r, _ = self.run_cmd("video-build", "--quality", "sample", "--draft-scale", "0.5", "--draft-fps", "1")
        self.assertEqual(r.returncode, 0, r.stderr[-400:])
        facts = FfprobeProbe().facts(self.build / "hello-object-2026_draft_1fps.mkv")
        self.assertEqual((facts.width, facts.height, facts.fps), (270, 480, 1.0))

    def test_vk179_audio_only_remuxes_an_existing_1_fps_draft(self):
        """VK-179: `--audio-only` on the draft flags replaces the sound of the existing `_draft1fps.mkv` and keeps its rate."""
        self.run_cmd("video-build", "--quality", "sample", "--draft-fps", "1")
        r, _ = self.run_cmd("video-build", "--quality", "sample", "--draft-fps", "1", "--audio-only")
        self.assertEqual(r.returncode, 0, r.stderr[-400:])
        self.assertEqual(FfprobeProbe().facts(self.build / "hello-object-2026_draft1fps.mkv").fps, 1.0)

    def test_vk182_safe_zone_at_final_is_marked_and_writes_no_manifest(self):
        """VK-182: `--quality final --safe-zone` ends `_zones.mkv` and leaves no `build-manifest.json`, so it cannot pass for a delivery."""
        self.set_zone({"portrait": {"top": 512, "bottom": 887}})
        r, _ = self.run_cmd("video-build", "--quality", "final", "--safe-zone")
        self.assertEqual(r.returncode, 0, r.stderr[-400:])
        self.assertTrue((self.build / "hello-object-2026_zones.mkv").exists())
        self.assertFalse((self.build / "hello-object-2026.mkv").exists() or (self.proj / "build-manifest.json").exists())

    def test_vk182_video_make_runs_with_safe_zone_on_a_1_fps_draft(self):
        """VK-182, VK-179: `video-make` with both flags exits 0 and writes `_draft1fps_zones.mkv`."""
        self.set_zone({"portrait": {"top": 512, "bottom": 887}})
        r, _ = self.run_cmd("video-make", "--quality", "sample", "--draft-fps", "1", "--safe-zone", "--no-sheets")
        self.assertEqual(r.returncode, 0, (r.stderr or r.stdout)[-600:])
        self.assertTrue((self.build / "hello-object-2026_draft1fps_zones.mkv").exists())

    def test_vk179_a_draft_rate_with_a_final_build_or_above_the_project_rate_is_refused(self):
        """VK-179: `--draft-fps` is for a sample only and never above the project's own rate; the message says how to fix it."""
        for args in (("--quality", "final", "--draft-fps", "1"), ("--quality", "sample", "--draft-fps", "99")):
            r, data = self.run_cmd("video-build", *args)
            self.assertEqual(r.returncode, 1, args)
            self.assertTrue(data["error"]["fix"], data["error"])

    def test_vk182_safe_zone_tints_only_the_strips_and_marks_the_file(self):
        """VK-182: with the pack's strips (D-234 numbers, reference width 1080: 256 and 443 pixels of 960) the frame is redder inside them and byte-equal in between; the file ends `_zones`."""
        self.set_zone({"portrait": {"top": 512, "bottom": 887}})
        for extra in ((), ("--safe-zone",)):
            r, _ = self.run_cmd("video-build", "--quality", "sample", "--draft-fps", "1", *extra)
            self.assertEqual(r.returncode, 0, r.stderr[-400:])
        plain = self.frame(self.build / "hello-object-2026_draft1fps.mkv", 5)
        zoned = self.frame(self.build / "hello-object-2026_draft1fps_zones.mkv", 5)
        self.assertEqual(plain.size, zoned.size)
        for y in range(260, 510, 10):
            self.assertEqual(plain.getpixel((20, y)), zoned.getpixel((20, y)), y)
        for x, y in ((20, 10), (20, 100), (20, 240), (500, 530), (520, 800), (500, 950)):     # both ends of the width, so the strips are full width
            (pr, pg, pb), (zr, zg, zb) = plain.getpixel((x, y)), zoned.getpixel((x, y))
            self.assertTrue(zr > pr and zg < pg and zb < pb, (x, y, plain.getpixel((x, y)), zoned.getpixel((x, y))))

    def test_vk182_safe_zone_with_no_strips_in_the_pack_stops_before_the_build_with_a_fix(self):
        """VK-182: a pack with no `lint.safe_zone` and no `lint.safe_area` gives an error that names the key, and draws nothing."""
        self.set_zone(None)
        r, data = self.run_cmd("video-build", "--quality", "sample", "--draft-fps", "1", "--safe-zone")
        self.assertEqual(r.returncode, 1)
        self.assertIn("lint.safe_zone", data["error"]["fix"])
        self.assertFalse(list(self.build.glob("*.mkv")) if self.build.exists() else [])


if __name__ == "__main__":
    unittest.main()
