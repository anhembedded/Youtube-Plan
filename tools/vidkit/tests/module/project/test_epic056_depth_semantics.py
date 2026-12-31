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
        # D-251 (OPT-B): origin-anchored default (0 -> parallax_px @ 720p).
        self.assertEqual((report[1]["shift_start_720"], report[1]["shift_end_720"], report[1]["actual_travel_720"]),
                         (0.0, 30.0, 30.0))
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

    def test_cli_wiring_depth_plate_spec_and_twopass_loudnorm(self):
        import argparse
        from vidkit.core import Loudness, SoundCue
        from vidkit.fx import as_plate_spec
        from vidkit.media.impl.ffmpeg_sound_mixer import FfmpegSoundMixer
        from vidkit.project.impl.dialogue_qc import phone_band_margin_db
        from vidkit.project.impl.video_build_cli import add_build_arguments
        from vidkit.project.impl.video_depth_prep_cli import add_depth_prep_arguments
        from vidkit.project.impl.video_sound_cli import add_sound_arguments
        pic = Picture(Image.new("RGBA", (8, 8), (0, 0, 0, 255)), (0, 0, 0))
        spec = as_plate_spec((pic, 12, 0.9, "screen"))
        self.assertEqual(spec[1:], (12, 0.9, "screen", 1.0, 1.0, None))
        pb = argparse.ArgumentParser(); add_build_arguments(pb)
        self.assertEqual(pb.parse_args(["proj", "--profile", "pilot720p15"]).profile, "pilot720p15")
        ps = argparse.ArgumentParser(); add_sound_arguments(ps)
        self.assertTrue(ps.parse_args(["proj", "--dialogue-qc"]).dialogue_qc)
        pd = argparse.ArgumentParser(); add_depth_prep_arguments(pd)
        self.assertEqual(pd.parse_args(["m.png", "--mask", "k.png", "--out", "o"]).background_fill, "blur-fill")
        class FakeRunner:
            def __init__(self): self.i = 0
            def run(self, cmd):
                self.i += 1
                return (0, "", "mean_volume: -18.0 dB" if self.i == 1 else "mean_volume: -42.0 dB")
        self.assertEqual(phone_band_margin_db(Path("v.wav"), Path("b.wav"), FakeRunner()), 24.0)
        measured = {"input_i": "-20.1", "input_tp": "-3.2", "input_lra": "5.0", "input_thresh": "-30.5", "target_offset": "0.1"}
        cmd = " ".join(FfmpegSoundMixer.command("ffmpeg", [SoundCue(Path("a.wav"), 0.0)], 3.0, Path("o.wav"), loudness=Loudness(-14.0, -1.0), measured=measured))
        self.assertIn("linear=true", cmd)
        self.assertIn("measured_I=-20.1", cmd)

    def test_prepare_depth_package_auto_mask_and_cli_xor(self):
        import argparse
        from vidkit.assets import AlphaPredictor, CutoutSettings, StandardArtifactMatter
        from vidkit.project.impl.video_depth_prep_cli import add_depth_prep_arguments, run_video_depth_prep

        class BoxPredictor(AlphaPredictor):
            def alpha(self, image):
                m = Image.new("L", image.size, 0)
                ImageDraw.Draw(m).rectangle((16, 6, 48, 30), fill=255)
                return m

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            master = Image.new("RGB", (64, 36), (30, 50, 70))
            ImageDraw.Draw(master).rectangle((16, 6, 48, 30), fill=(220, 180, 140))
            mp = root / "hero.png"
            master.save(mp)
            matter = StandardArtifactMatter(BoxPredictor(), None)
            report = prepare_depth_package(mp, None, root / "out", matter=matter, settings=CutoutSettings(defringe=False))
            self.assertEqual(report["mask_source"], "auto-matting")
            self.assertTrue((root / "out" / report["files"]["subject"]).is_file())
            self.assertGreater(report["subject_coverage"], 0.2)
            p = argparse.ArgumentParser()
            add_depth_prep_arguments(p)
            self.assertEqual(run_video_depth_prep(p.parse_args([str(mp), "--out", str(root / "o1")])), 1)
            self.assertEqual(run_video_depth_prep(p.parse_args([str(mp), "--mask", "k.png", "--auto-mask", "--out", str(root / "o2")])), 1)

    def test_regression_depth_plates_stay_lazy_and_avoid_rgba_copy(self):
        """Incident 2026-12-31: _depth_layers pinned resolved RGBA plates outside BoundedPictureCache and ImageStore copied RGBA."""
        from vidkit.assets.impl.image_store import ImageStore
        from vidkit.core import PictureReference

        class LazyRef(PictureReference):
            def __init__(self, pic: Picture):
                self._pic, self.resolves = pic, 0
            @property
            def size(self) -> tuple[int, int]: return self._pic.size
            def with_backdrop(self, colour): return LazyRef(self._pic.with_backdrop(colour))
            def resolve(self) -> Picture:
                self.resolves += 1
                return self._pic

        size = (32, 32)
        refs = {k: LazyRef(Picture(Image.new("RGBA", size, c), (0, 0, 0), path=f"{k}.png"))
                for k, c in (("master", (10, 20, 30, 255)), ("bg", (20, 30, 40, 255)), ("sub", (200, 100, 50, 128)))}
        spec = {"fx": "cinematic-fullbleed", "picture": "master",
                "depth_stack": [{"picture": "bg", "role": "background", "blur_px": 2},
                                {"picture": "sub", "role": "subject"}]}
        bg_plate, sub_plate = CinematicFullbleedFactory().make(spec, replace(scope(), pictures=refs))._depth
        self.assertIsInstance(bg_plate.picture, PictureReference)
        self.assertIs(sub_plate.picture, refs["sub"])
        self.assertEqual(refs["bg"].resolves, 1)
        self.assertEqual(bg_plate.picture.with_backdrop((1, 2, 3)).resolve().path, "bg.png")

        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "rgba.png"
            Image.new("RGBA", (16, 16), (11, 22, 33, 144)).save(p)
            loaded = ImageStore().load(p)
            self.assertEqual((loaded.image.mode, loaded.image.getpixel((0, 0))), ("RGBA", (11, 22, 33, 144)))
