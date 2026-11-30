"""`video-review --project` finds the delivery plan and subtitle file of the build it looks at (VK-105)."""
import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from tests.module.project.test_video_project import make
from vidkit.core import MediaFacts, VidkitError
from vidkit.project import ProjectReviewTargetResolver
from vidkit.project.models.options import ReviewOptions
from vidkit.qa import DeliveryChecks


class TestReviewTarget(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.tmp = Path(self._tmp.name)
        self.folder = make(self.tmp)

    def resolve(self, video, **changes):
        return ProjectReviewTargetResolver().resolve(ReviewOptions(Path(video), project=self.folder, repo=self.tmp, **changes))

    def test_each_build_suffix_finds_its_own_subtitle_file(self):
        """VK-105"""
        (self.folder / "build").mkdir()
        self.assertIsNone(self.resolve("v.mkv").srt)                    # no delivery file: the review still runs
        for suffix in ("", "_preview", "_draft"):
            (self.folder / "build" / f"v{suffix}_CC_youtube.srt").write_text("1\n", encoding="utf-8")
            found = self.resolve(f"v{suffix}.mkv")
            self.assertEqual((found.plan.burned, found.srt.name), (True, f"v{suffix}_CC_youtube.srt"))

    def test_a_scene_clip_or_another_video_is_an_error(self):
        """VK-105"""
        for name in ("v_SC-1.mkv", "other.mkv"):
            with self.assertRaises(VidkitError):
                self.resolve(name)

    def test_a_given_subtitle_file_wins_and_a_silent_project_has_none(self):
        """VK-105"""
        self.assertEqual(self.resolve("v.mkv", srt=Path("mine.srt")).srt, Path("mine.srt"))
        file = self.folder / "project.json"
        file.write_text(file.read_text(encoding="utf-8").replace('"output"', '"delivery": {"speech": false}, "output"'), encoding="utf-8")
        found = self.resolve("v.mkv", srt=Path("mine.srt"))
        self.assertEqual((found.plan.speech, found.srt), (False, None))

    def test_without_a_project_the_options_are_unchanged_and_only_the_container_is_checked(self):
        """VK-105"""
        options = ReviewOptions(Path("v.mkv"))
        self.assertIs(ProjectReviewTargetResolver().resolve(options), options)
        rows = DeliveryChecks(None).rows(Path("v.mkv"), MediaFacts(90, 160, 10.0, 1.0, 1, 1, "matroska,webm"), options.plan)
        self.assertEqual([r.id for r in rows], ["DL-1"])


if __name__ == "__main__":
    unittest.main()
