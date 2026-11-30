import argparse
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

from vidkit.core import VidkitError
from vidkit.project.impl.video_frame_cli import add_frame_arguments, run_video_frame
from vidkit.project.impl.video_make_cli import run_video_make
from vidkit.project.impl.video_review_cli import run_video_review
from vidkit.project.impl.video_scene_cli import run_video_scene
from vidkit.project.impl.json_project_loader import JsonProjectLoader
from vidkit.project.impl.video_build_cli import compose_video, load_pack

ROOT = Path(__file__).resolve().parents[4]


class TestRegressionEpic016B(unittest.TestCase):
    def test_regression_video_review_niche_without_repo_finds_root(self):
        """VK-48, incident 2026-11-17: video-review --niche stopped with NameError: name '_repo_root' is not defined when --repo was not given."""
        # Point to a real video or mock probe facts, ensuring _repo_root is resolved without NameError
        video = ROOT / "tools" / "vidkit" / "examples" / "sample-video" / "sample.mp4"
        args = argparse.Namespace(
            video=video,
            srt=None,
            out=Path("review_out"),
            step=None,
            no_sheets=True,
            niche="AMN-8",
            repo=None,
        )
        with patch("vidkit.project.impl.video_review_cli.FallbackProbe") as mock_probe, \
             patch("vidkit.project.impl.video_review_cli.MeterVideoChecks") as mock_checks, \
             patch("vidkit.project.impl.video_review_cli.table", return_value=""):
            mock_facts = MagicMock(duration=10.0, fps=30.0, width=1080, height=1920, container="matroska,webm", subtitles=())
            mock_probe.return_value.facts.return_value = mock_facts
            mock_checks.return_value.rows.return_value = []
            # This must run without NameError ('_repo_root')
            code = run_video_review(args)
            self.assertEqual(code, 0)

    def test_regression_accel_argument_forwarded_to_compose_video(self):
        """VK-48, incident 2026-11-17: --accel was dropped by video-make and video-scene, and video-frame lacked the option."""
        # 1. video-frame argument parsing has --accel
        parser = argparse.ArgumentParser()
        add_frame_arguments(parser)
        parsed = parser.parse_args(["some/folder", "--at", "1.0", "--accel", "pillow"])
        self.assertEqual(parsed.accel, "pillow")

        # 2. video-frame passes accel to compose_video
        with patch("vidkit.project.impl.video_frame_cli.JsonProjectLoader") as mock_pl, \
             patch("vidkit.project.impl.video_frame_cli.load_pack") as mock_lp, \
             patch("vidkit.project.impl.video_frame_cli.compose_video") as mock_cv:
            mock_proj = MagicMock(output=Path("out"), folder=Path("folder"))
            mock_pl.return_value.load.return_value = mock_proj
            mock_built = MagicMock(seconds=5.0)
            mock_built.scene.frame.return_value.convert.return_value.save = MagicMock()
            mock_cv.return_value = (mock_built, MagicMock(), MagicMock())
            run_video_frame(parsed)
            mock_cv.assert_called_once()
            self.assertEqual(mock_cv.call_args[1].get("accel"), "pillow")

        # 3. video-scene passes accel to compose_video
        scene_args = argparse.Namespace(
            folder=Path("folder"),
            scenes=["SC-1"],
            quality="sample",
            encoder="libx264",
            accel="pillow",
            workers=1,
            out=None,
            repo=ROOT,
        )
        with patch("vidkit.project.impl.video_scene_cli.JsonProjectLoader") as mock_pl, \
             patch("vidkit.project.impl.video_scene_cli.load_pack") as mock_lp, \
             patch("vidkit.project.impl.video_scene_cli.compose_video") as mock_cv:
            mock_proj = MagicMock(output=Path("out"), folder=Path("folder"))
            mock_pl.return_value.load.return_value = mock_proj
            mock_cv.side_effect = VidkitError("stop after compose")
            run_video_scene(scene_args, workers=1)
            mock_cv.assert_called_once()
            self.assertEqual(mock_cv.call_args[1].get("accel"), "pillow")

        # 4. video-make passes accel to run_video_build
        make_args = argparse.Namespace(
            folder=Path("folder"),
            quality="sample",
            encoder="libx264",
            accel="pillow",
            workers=1,
            accept=False,
            no_sheets=True,
            clips=None,
            longest_pauses=[],
            repo=ROOT,
        )
        with patch("vidkit.project.impl.video_make_cli.JsonProjectLoader") as mock_pl, \
             patch("vidkit.project.impl.video_make_cli.load_pack") as mock_lp, \
             patch("vidkit.project.impl.video_make_cli.FileProjectChecker") as mock_fpc, \
             patch("vidkit.project.impl.video_make_cli._prep_subtitles", return_value=0), \
             patch("vidkit.project.impl.video_make_cli.run_video_build") as mock_rvb:
            mock_pl.return_value.load.return_value = MagicMock(folder=Path("folder"))
            mock_fpc.return_value.check.return_value = []
            mock_rvb.return_value = 0
            with patch("vidkit.project.impl.video_make_cli._review_and_record", return_value=0):
                run_video_make(make_args, workers=1)
                mock_rvb.assert_called_once()
                build_ns = mock_rvb.call_args[0][0]
                self.assertEqual(getattr(build_ns, "accel", None), "pillow")

    def test_regression_music_bed_default_level_comes_from_niche_pack(self):
        """VK-48, incident 2026-11-17 (D-132, D-134): music bed default 28 dB was hardcoded in builder and broke older projects whose pack range changed to 18-26 dB."""
        # Test VP-003_en and VP-004_vi load and compose without bed_below_db range error
        p3 = ROOT / "Docs" / "Niches" / "AMN-8_Museum-Object-Stories" / "Videos" / "crowned-buddha-altarpiece-2026" / "produce" / "VP-003_en"
        p4 = ROOT / "Docs" / "Niches" / "AMN-8_Museum-Object-Stories" / "Videos" / "crowned-buddha-altarpiece-2026" / "produce" / "VP-004_vi"
        for p in (p3, p4):
            project = JsonProjectLoader(ROOT).load(p)
            pack = load_pack(project, ROOT)
            built, ctx, linter = compose_video(project, pack)
            self.assertGreater(len(built.scene.scene_names), 0)
