"""Regression & contract tests for EPIC-056 (VK-DEPTH-01..08, VK-PERF-01/02, VK-AUD-01, VK-QC-01)."""
from __future__ import annotations

import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

from PIL import Image, ImageDraw

from tests.fakes.doubles import make_ctx
from tests.module.project.test_comic_factories import scope
from vidkit.assets.impl.depth_prep import prepare_depth_package
from vidkit.core import Crop, Picture, VidkitError
from vidkit.fx.impl.cinematic_depth import composite_depth, depth_motion_report
from vidkit.project.impl.cinematic_factory import CinematicFullbleedFactory
from vidkit.project.impl.dialogue_qc import worst_windows, write_dialogue_qc_csv
from vidkit.project.impl.render_profiles import resolve_render_profile


class TestEpic056(unittest.TestCase):
    def test_single_clock_exact_travel_and_report(self):
        bg = Picture(Image.new("RGBA", (100, 100), (10, 20, 30, 255)), (0, 0, 0))
        sub_img = Image.new("RGBA", (100, 100), (0, 0, 0, 0))
        sub_img.putpixel((50, 50), (240, 200, 40, 255))
        sub = Picture(sub_img, (0, 0, 0))
        layers = ((bg, 0, 1, "normal"), (sub, 30, 1, "normal", 1.0, 1.0, (0.5, 0.5)))
        report = depth_motion_report(layers, (1280, 720))
        self.assertEqual((report[1]["shift_start_720"], report[1]["shift_end_720"], report[1]["actual_travel_720"]),
                         (-15.0, 15.0, 30.0))
        # At 720p output with scale=1, a 10px shift across u=0..1 puts the dot left at u=0 and right at u=1.
        small_layers = ((bg, 0, 1, "normal"), (sub, 10, 1, "normal", 1.0, 1.0, (0.5, 0.5)))
        # Verify at u=0 vs u=1 on a 100x720 crop equivalent (scaled cleanly).
        base = Image.new("RGB", (100, 100), (0, 0, 0))
        start = composite_depth(base, small_layers, Crop(0, 0, 100), (100, 100), 0.0, make_ctx(), u=0.0)
        end = composite_depth(base, small_layers, Crop(0, 0, 100), (100, 100), 0.0, make_ctx(), u=1.0)
        sx = max(range(100), key=lambda x: start.getpixel((x, 50))[0])
        ex = max(range(100), key=lambda x: end.getpixel((x, 50))[0])
        self.assertLess(sx, ex)

    def test_role_order_enforced(self):
        size = (64, 64)
        master = Picture(Image.new("RGB", size, (10, 20, 30)), (0, 0, 0))
        bg = Picture(Image.new("RGBA", size, (20, 30, 40, 255)), (0, 0, 0))
        sub = Picture(Image.new("RGBA", size, (200, 100, 50, 128)), (0, 0, 0))
        fg = Picture(Image.new("RGBA", size, (10, 10, 10, 120)), (0, 0, 0))
        sc = replace(scope(), pictures={"master": master, "bg": bg, "sub": sub, "fg": fg})
        bad = {"fx": "cinematic-fullbleed", "picture": "master",
               "depth_stack": [{"picture": "bg", "role": "background"},
                               {"picture": "fg", "role": "foreground"},
                               {"picture": "sub", "role": "subject"}]}
        with self.assertRaises(VidkitError):
            CinematicFullbleedFactory().make(bad, sc)

    def test_render_profiles_and_dialogue_qc_csv(self):
        p = resolve_render_profile("pilot720p15")
        self.assertEqual((p["size"], p["fps"], p["preset"]), ((1280, 720), 15, "veryfast"))
        with self.assertRaises(VidkitError):
            resolve_render_profile("unknown-profile")
        rows = [{"start": 0.0, "end": 1.0, "voice_over_bgm_db": 20.0},
                {"start": 1.0, "end": 2.0, "voice_over_bgm_db": 6.0}]
        self.assertEqual(worst_windows(rows, 1)[0]["voice_over_bgm_db"], 6.0)
        with tempfile.TemporaryDirectory() as tmp:
            out = write_dialogue_qc_csv(Path(tmp) / "qc.csv", rows)
            self.assertTrue(out.is_file())
            self.assertIn("voice_over_bgm_db", out.read_text(encoding="utf-8"))

    def test_prepare_depth_package_emits_sheet_and_suggested_stack(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            master = Image.new("RGB", (64, 36), (30, 50, 70))
            ImageDraw.Draw(master).rectangle((20, 8, 44, 30), fill=(220, 180, 140))
            mask = Image.new("L", (64, 36), 0)
            ImageDraw.Draw(mask).rectangle((20, 8, 44, 30), fill=255)
            mp, mkp = root / "hero.png", root / "mask.png"
            master.save(mp)
            mask.save(mkp)
            report = prepare_depth_package(mp, mkp, root / "out", fill_method="blur-fill")
            self.assertTrue((root / "out" / report["files"]["sheet"]).is_file())
            self.assertGreater(report["subject_coverage"], 0.1)
            self.assertEqual(report["suggested_depth_stack"][0]["role"], "background")
