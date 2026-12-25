"""VK-93: `video-cutout` on files and folders, with a report, a sheet, kept outputs and a clear stop when the matting packages are missing."""
import json
import struct
import tempfile
import unittest
import zlib
from pathlib import Path
from unittest.mock import patch

from PIL import Image

from tests.fakes.doubles import RecordingReporter
from tests.fakes.matting import BoxAlphaPredictor, MissingPredictor, PaintingEstimator
from vidkit.assets import AssetError, PillowCutoutSheet, RembgAlphaPredictor, StandardArtifactMatter
from vidkit.project.impl.video_cutout_cli import StandardCutoutCommand
from vidkit.project.models.options import CutoutOptions


class TestVideoCutout(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.photos = self.root / "photos"
        self.photos.mkdir()
        for name, colour in (("VA-1.jpg", (200, 10, 10)), ("VA-2.png", (10, 200, 10))):
            Image.new("RGB", (40, 30), colour).save(self.photos / name)

    def run_command(self, predictor=None, inputs=None, **extra):
        reporter = RecordingReporter()
        matter = StandardArtifactMatter(predictor or BoxAlphaPredictor((10, 8, 30, 22)), PaintingEstimator())
        code = StandardCutoutCommand(matter, PillowCutoutSheet(cell=32), reporter).run(
            CutoutOptions(inputs=tuple(inputs or (self.photos,)), out=self.root / "out", **extra))
        return code, reporter

    def test_folder_batch_writes_cutouts_report_and_sheet_and_keeps_existing_files(self):
        """VK-93: batch output, `cutout-report.json`, the contact sheet; a second run keeps files unless `--force`."""
        code, _ = self.run_command()
        out = self.root / "out"
        self.assertEqual(code, 0)
        with Image.open(out / "VA-1-cutout.png") as im:
            self.assertEqual((im.mode, im.getpixel((0, 0))[3], im.getpixel((15, 10))[3]), ("RGBA", 0, 255))
        report = json.loads((out / "cutout-report.json").read_text(encoding="utf-8"))
        self.assertEqual(sorted(report["items"]), ["VA-1.jpg", "VA-2.png"])
        self.assertEqual(report["items"]["VA-2.png"]["core_pixels"], 280)
        with Image.open(out / "contact-sheet.png") as sheet:
            self.assertEqual(sheet.width, 96)
        code, reporter = self.run_command()
        self.assertEqual((code, len(reporter.errors)), (1, 2))
        self.assertEqual(self.run_command(force=True)[0], 0)

    def report(self):
        return json.loads((self.root / "out" / "cutout-report.json").read_text(encoding="utf-8"))

    def test_manual_mask_preserves_alignment_and_existing_alpha(self):
        source = self.photos / "manual.png"
        Image.new("RGBA", (40, 30), (80, 40, 20, 128)).save(source)
        mask = self.root / "mask.png"
        Image.new("L", (40, 30), 128).save(mask)
        code, _ = self.run_command(inputs=(source,), manual_mask=mask)
        self.assertEqual(code, 0)
        with Image.open(self.root / "out" / "manual-cutout.png") as image:
            self.assertEqual(image.size, (40, 30))
            self.assertEqual(image.getpixel((5, 5)), (80, 40, 20, 64))
        self.assertEqual(self.report()["items"]["manual.png"]["method"], "manual-mask")

    def test_manual_mask_wrong_size_reports_failure(self):
        mask = self.root / "mask.png"
        Image.new("L", (5, 5), 255).save(mask)
        code, _ = self.run_command(inputs=(self.photos / "VA-2.png",), manual_mask=mask)
        self.assertEqual(code, 1)

    def test_manual_mask_exports_filled_background_with_hash(self):
        source = self.photos / "VA-2.png"
        mask = self.root / "mask.png"
        Image.new("L", (40, 30), 0).save(mask)
        code, _ = self.run_command(inputs=(source,), manual_mask=mask, background_fill="blur-fill")
        self.assertEqual(code, 0)
        entry = self.report()["items"]["VA-2.png"]
        self.assertEqual(entry["background_fill"], "blur-fill")
        self.assertTrue((self.root / "out" / entry["background"]).is_file())
        self.assertEqual(len(entry["background_sha256"]), 64)

    def test_force_background_publish_failure_restores_previous_pair(self):
        source = self.photos / "VA-2.png"
        mask = self.root / "mask.png"
        Image.new("L", (40, 30), 128).save(mask)
        options = dict(inputs=(source,), manual_mask=mask, background_fill="blur-fill")
        self.assertEqual(self.run_command(**options)[0], 0)
        out = self.root / "out"
        cut, bg = out / "VA-2-cutout.png", out / "VA-2-bg.png"
        before = (cut.read_bytes(), bg.read_bytes(), self.report()["items"][source.name])
        Image.new("L", (40, 30), 64).save(mask)
        original_replace = Path.replace

        def fail_background(path, destination):
            if path.name == "VA-2-bg.png.part":
                raise OSError("simulated background publication failure")
            return original_replace(path, destination)

        with patch.object(Path, "replace", fail_background):
            self.assertEqual(self.run_command(force=True, **options)[0], 1)
        self.assertEqual((cut.read_bytes(), bg.read_bytes()), before[:2])
        self.assertEqual(self.report()["items"][source.name], before[2])
        self.assertFalse(list(out.glob("*.part")))

    def test_force_background_stage_failure_preserves_previous_pair(self):
        source, mask = self.photos / "VA-2.png", self.root / "mask.png"
        Image.new("L", (40, 30), 128).save(mask)
        options = dict(inputs=(source,), manual_mask=mask, background_fill="blur-fill")
        self.assertEqual(self.run_command(**options)[0], 0)
        out = self.root / "out"
        cut, bg = out / "VA-2-cutout.png", out / "VA-2-bg.png"
        before = (cut.read_bytes(), bg.read_bytes(), self.report()["items"][source.name])
        original_save = Image.Image.save

        def fail_background(image, path, *args, **kwargs):
            if Path(path).name == "VA-2-bg.png.part":
                raise OSError("simulated background staging failure")
            return original_save(image, path, *args, **kwargs)

        with patch.object(Image.Image, "save", fail_background):
            self.assertEqual(self.run_command(force=True, **options)[0], 1)
        self.assertEqual((cut.read_bytes(), bg.read_bytes()), before[:2])
        self.assertEqual(self.report()["items"][source.name], before[2])
        self.assertFalse(list(out.glob("*.part")))

    def test_regression_no_photograph_is_ever_overwritten_and_the_report_keeps_earlier_runs(self):
        """VK-93: incident of the 2026-11-29 review: a rerun emptied the report, and --force or --contact-sheet could replace a photograph."""
        out = self.root / "out"
        self.assertEqual(self.run_command()[0], 0)
        self.assertEqual(self.run_command()[0], 1)
        self.assertEqual(sorted(self.report()["items"]), ["VA-1.jpg", "VA-2.png"])
        self.assertTrue(all("cutout" in e and not Path(e["source"]).is_absolute() for e in self.report()["items"].values()))
        extra = self.root / "extra"
        extra.mkdir()
        Image.new("RGB", (40, 30), (1, 1, 200)).save(extra / "VA-3.png")
        self.assertEqual(self.run_command(inputs=(extra,))[0], 0)
        self.assertEqual(sorted(self.report()["items"]), ["VA-1.jpg", "VA-2.png", "VA-3.png"])
        with Image.open(out / "contact-sheet.png") as sheet:
            self.assertGreaterEqual(sheet.height, 3 * 32)
        photo = self.photos / "VA-1.jpg"
        before = photo.read_bytes()
        self.assertEqual(self.run_command(sheet=photo, force=True)[0], 1)
        Image.new("RGB", (40, 30)).save(self.photos / "VA-1-cutout.png")
        clash = (self.photos / "VA-1-cutout.png").read_bytes()
        code, _ = self.run_command(inputs=(photo, self.photos / "VA-1-cutout.png"), force=True)
        reporter_out = StandardCutoutCommand(StandardArtifactMatter(BoxAlphaPredictor((10, 8, 30, 22)), None), PillowCutoutSheet(cell=32), RecordingReporter())
        self.assertEqual(reporter_out.run(CutoutOptions((photo, self.photos / "VA-1-cutout.png"), self.photos, force=True)), 1)
        self.assertEqual((photo.read_bytes(), (self.photos / "VA-1-cutout.png").read_bytes()), (before, clash))
        mine = self.root / "mine"
        mine.mkdir()
        for name in ("VA-5.png", "board.png"):
            Image.new("RGB", (40, 30), (3, 3, 3)).save(mine / name)
        board = (mine / "board.png").read_bytes()
        self.assertEqual(self.run_command(inputs=(mine,), sheet=mine / "board.png", force=True)[0], 1)
        self.assertEqual((mine / "board.png").read_bytes(), board)
        again = StandardCutoutCommand(StandardArtifactMatter(BoxAlphaPredictor((10, 8, 30, 22)), None), PillowCutoutSheet(cell=32), RecordingReporter())
        for _ in range(2):
            self.assertEqual(again.run(CutoutOptions((mine,), mine, force=True)), 0)
        self.assertEqual(sorted(p.name for p in mine.glob("*-cutout.png")), ["VA-5-cutout.png", "board-cutout.png"])
        other = self.root / "keep.png"
        other.write_bytes(before)
        self.assertEqual(self.run_command(sheet=other)[0], 1)
        self.assertEqual(other.read_bytes(), before)

    def test_orientation_and_colour_profile_are_carried(self):
        """VK-93: the EXIF orientation is applied and the colour profile of an RGB photograph stays with the cut-out."""
        exif = Image.Exif()
        exif[0x0112] = 6
        Image.new("RGB", (40, 30), (5, 6, 7)).save(self.photos / "VA-9.jpg", exif=exif, icc_profile=b"profile-bytes")
        self.assertEqual(self.run_command(predictor=BoxAlphaPredictor((5, 5, 20, 30)), inputs=(self.photos / "VA-9.jpg",))[0], 0)
        with Image.open(self.root / "out" / "VA-9-cutout.png") as cut:
            self.assertEqual((cut.size, cut.info.get("icc_profile")), ((30, 40), b"profile-bytes"))

    def test_regression_a_failing_model_or_save_is_reported_and_leaves_no_part_file(self):
        """VK-93, VK-42: incident of the 2026-11-29 review: a model error ended the batch with a traceback and no report."""
        class Fails(BoxAlphaPredictor):
            def alpha(self, image):
                if image.getpixel((0, 0))[0] > 100:
                    raise RuntimeError("out of memory")
                return super().alpha(image)
        code, reporter = self.run_command(Fails((10, 8, 30, 22)))
        self.assertEqual((code, len(reporter.errors)), (1, 1))
        self.assertEqual(sorted(self.report()["items"]), ["VA-1.jpg", "VA-2.png"])
        self.assertIn("error", self.report()["items"]["VA-1.jpg"])
        self.assertEqual(list((self.root / "out").glob("*.part")), [])

    @staticmethod
    def png16(path: Path) -> None:
        """A 40x30 PNG with 16 bits a channel in colour, which Pillow cannot write itself."""
        rows = b"".join(b"\x00" + b"\x12\xff" * 3 * 40 for _ in range(30))
        chunk = lambda kind, data: struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
        path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 40, 30, 16, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))

    def test_regression_sixteen_bit_colour_is_refused(self):
        """VK-93: incident of the second 2026-11-29 review: 16-bit colour was read as 8-bit and cut out with exit 0."""
        self.png16(self.photos / "VA-16.png")
        code, reporter = self.run_command(inputs=(self.photos / "VA-16.png",))
        self.assertEqual(code, 1)
        self.assertIn("more than 8 bits", reporter.errors[0])
        self.assertFalse((self.root / "out" / "VA-16-cutout.png").exists())

    def test_regression_outputs_never_replace_each_other_and_a_replaced_cutout_loses_its_old_row(self):
        """VK-93: incident of the second 2026-11-29 review: a sheet path equal to a cut-out destroyed it, and two photographs shared one cut-out in the report."""
        out = self.root / "out"
        self.assertEqual(self.run_command(sheet=out / "VA-1-cutout.png")[0], 1)
        self.assertEqual(self.run_command()[0], 0)
        kept = (out / "VA-2-cutout.png").read_bytes()
        extra = self.root / "extra"
        extra.mkdir()
        Image.new("RGB", (40, 30), (1, 1, 200)).save(extra / "VA-1.png")
        self.assertEqual(self.run_command(inputs=(extra,), sheet=out / "VA-2-cutout.png", force=True)[0], 1)
        self.assertEqual((out / "VA-2-cutout.png").read_bytes(), kept)
        self.assertEqual(self.run_command(inputs=(extra,), force=True)[0], 0)
        self.assertEqual(sorted(self.report()["items"]), ["VA-1.png", "VA-2.png"])

    def test_regression_a_bad_earlier_photograph_does_not_cost_the_report(self):
        """VK-93: incident of the second 2026-11-29 review: one unreadable earlier photograph stopped the report being written."""
        self.assertEqual(self.run_command()[0], 0)
        (self.photos / "VA-1.jpg").write_bytes(b"broken")
        extra = self.root / "extra"
        extra.mkdir()
        Image.new("RGB", (40, 30), (1, 1, 200)).save(extra / "VA-3.png")
        code, reporter = self.run_command(inputs=(extra,))
        self.assertEqual(code, 0)
        self.assertIn("VA-3.png", self.report()["items"])
        self.assertIn("left off the contact sheet", reporter.errors[0])

    def test_a_failed_save_leaves_no_part_file_and_an_unreadable_report_is_not_replaced(self):
        """VK-93: a cut-out that cannot be put in place leaves nothing behind; a report that cannot be read is kept and the run refused."""
        with patch.object(Path, "replace", side_effect=OSError("disk full")):
            self.assertEqual(self.run_command()[0], 1)
        self.assertEqual(list((self.root / "out").glob("*.part")), [])
        report = self.root / "out" / "cutout-report.json"
        report.write_text("not json", encoding="utf-8")
        self.assertEqual(self.run_command(force=True)[0], 1)
        self.assertEqual(report.read_text(encoding="utf-8"), "not json")

    def test_an_error_of_the_model_runtime_is_an_asset_error(self):
        """VK-93, VK-42: what the model runtime raises reaches the caller as a vidkit error with a fix."""
        def boom(image, session, only_mask):
            raise RuntimeError("allocation failed")
        with patch.object(RembgAlphaPredictor, "_open", return_value=boom), self.assertRaises(AssetError):
            RembgAlphaPredictor("m", None).alpha(Image.new("RGB", (4, 4)))

    def test_one_bad_photograph_does_not_stop_the_others(self):
        """VK-93: a broken file is reported and the rest are cut."""
        (self.photos / "VA-0.jpg").write_bytes(b"not a picture")
        code, reporter = self.run_command()
        self.assertEqual(code, 1)
        self.assertTrue((self.root / "out" / "VA-2-cutout.png").is_file())
        self.assertIn("VA-0.jpg", reporter.errors[0])

    def test_missing_matting_packages_and_clashing_names_stop_the_run(self):
        """VK-93: without `[matting]` the command fails with the install command; two inputs with one output name are refused."""
        code, _ = self.run_command(MissingPredictor())
        self.assertEqual(code, 1)
        self.assertEqual(list((self.root / "out").glob("*.png")), [])
        Image.new("RGB", (4, 4)).save(self.photos / "VA-1.png")
        self.assertEqual(self.run_command()[0], 1)
        self.assertEqual(self.run_command(inputs=(self.root / "nothing",))[0], 1)

    def test_regression_a_grey_photograph_keeps_its_colour_profile(self):
        """VK-93, D-177: a grey photograph lost its colour profile when cut out (second D-070 review of EPIC-024, 2026-11-29)."""
        grey = Image.new("L", (64, 64), 20)
        for y in range(16, 48):
            for x in range(16, 48):
                grey.putpixel((x, y), 200)
        src = self.photos / "VA-G.png"
        grey.save(src, icc_profile=b"grey-profile-test")
        code, _ = self.run_command(predictor=BoxAlphaPredictor((16, 16, 48, 48)), inputs=(src,))
        self.assertEqual(code, 0)
        with Image.open(self.root / "out" / "VA-G-cutout.png") as cut:
            self.assertEqual(cut.mode, "LA")
            self.assertEqual(cut.info.get("icc_profile"), b"grey-profile-test")
            for y in range(64):
                for x in range(64):
                    l_val, a_val = cut.getpixel((x, y))
                    if a_val == 255:
                        self.assertEqual(l_val, grey.getpixel((x, y)))


if __name__ == "__main__":
    unittest.main()
