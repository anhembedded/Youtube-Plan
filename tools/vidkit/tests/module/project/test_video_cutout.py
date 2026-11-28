"""VK-93: `video-cutout` on files and folders, with a report, a sheet, kept outputs and a clear stop when the matting packages are missing."""
import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from tests.fakes.doubles import RecordingReporter
from tests.fakes.matting import BoxAlphaPredictor, MissingPredictor, PaintingEstimator
from vidkit.assets import PillowCutoutSheet, StandardArtifactMatter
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


if __name__ == "__main__":
    unittest.main()
