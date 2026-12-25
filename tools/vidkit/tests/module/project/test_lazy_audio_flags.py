"""Regression tests for lazy audio in video-frame and --no-audio/--images-only in video-build."""
from __future__ import annotations

import argparse
import unittest
from unittest import mock

from vidkit.project.impl.video_build_cli import add_build_arguments, compose_video
from vidkit.project.impl.video_frame_cli import StandardFrameCommand, add_frame_arguments
from vidkit.project.models.options import FrameOptions


class TestLazyAudioFlags(unittest.TestCase):
    def test_cli_flags_default_and_parse(self):
        pf = argparse.ArgumentParser()
        add_frame_arguments(pf)
        self.assertFalse(pf.parse_args(["proj", "--at", "1"]).with_audio)
        self.assertTrue(pf.parse_args(["proj", "--at", "1", "--with-audio"]).with_audio)
        pb = argparse.ArgumentParser()
        add_build_arguments(pb)
        self.assertFalse(pb.parse_args(["proj"]).no_audio)
        self.assertTrue(pb.parse_args(["proj", "--no-audio"]).no_audio)
        self.assertTrue(pb.parse_args(["proj", "--images-only"]).no_audio)

    def test_video_frame_calls_compose_video_with_dry_true_by_default(self):
        from pathlib import Path
        from types import SimpleNamespace
        fake_built = SimpleNamespace(scene=SimpleNamespace(placed_layers=lambda: ()))
        with mock.patch("vidkit.project.impl.video_frame_cli.compose_video", return_value=(fake_built, None, None)) as m:
            cmd = StandardFrameCommand(None, SimpleNamespace(load=lambda n: None), SimpleNamespace())
            cmd._build(FrameOptions(folder=Path("p")), SimpleNamespace(niche="N"), Path("."))
            self.assertTrue(m.call_args.kwargs["dry"])
            cmd._build(FrameOptions(folder=Path("p"), with_audio=True), SimpleNamespace(niche="N"), Path("."))
            self.assertFalse(m.call_args.kwargs["dry"])

    def test_compose_video_skips_audio_planner_when_dry(self):
        from pathlib import Path
        from types import SimpleNamespace
        project = SimpleNamespace(folder=Path("p"), height=1080, width=1920, timeline=Path("t.json"))
        pack = SimpleNamespace(theme=None, font_family="x", fonts=None, niche_dir=None,
                               assets=SimpleNamespace(max_image_bytes=1), focus_height=0.5, map=None)
        fake_builder = SimpleNamespace(build=lambda p: SimpleNamespace(origins=(), motion_texts=()))
        with mock.patch("vidkit.project.impl.video_build_cli.ProjectAudioPlanner") as m_planner, \
             mock.patch("vidkit.project.impl.video_build_cli.FfmpegLevelMeter") as m_meter, \
             mock.patch("vidkit.project.impl.video_build_cli._motion_cache", return_value=None), \
             mock.patch("vidkit.project.impl.video_build_cli.FileFontSource"), \
             mock.patch("vidkit.project.impl.video_build_cli.PolicyMapChecker"), \
             mock.patch("vidkit.project.impl.video_build_cli.standard_layer_registry"), \
             mock.patch("vidkit.project.impl.video_build_cli.replace", side_effect=lambda obj, **kw: obj), \
             mock.patch("vidkit.project.impl.video_build_cli.timeline_builder", return_value=fake_builder), \
             mock.patch("vidkit.project.impl.video_build_cli.lint_rules", return_value=()):
            compose_video(project, pack, dry=True)
            m_planner.assert_not_called()
            m_meter.assert_not_called()

    def test_video_frame_sheet_streams_60_frames_per_page(self):
        import tempfile
        from pathlib import Path
        from types import SimpleNamespace
        from PIL import Image
        recorded = []
        reporter = SimpleNamespace(info=lambda *a: None, record_output=lambda k, p: recorded.append(p.name))
        cmd = StandardFrameCommand(None, None, reporter)
        fake_img = Image.new("RGB", (8, 8), (20, 40, 60))
        built = SimpleNamespace(scene=SimpleNamespace(composition=SimpleNamespace(fps=10), slots=(), scenes=()))
        times = [float(i) for i in range(125)]
        with tempfile.TemporaryDirectory() as tmp, \
             mock.patch.object(StandardFrameCommand, "_draw", return_value=fake_img), \
             mock.patch("vidkit.project.impl.video_frame_cli.scene_at", return_value="SC-1"):
            mapping = cmd._sheet(FrameOptions(folder=Path("p"), sheet=True), built, None, times, Path(tmp))
        self.assertEqual(recorded, ["sheet_01.png", "sheet_02.png", "sheet_03.png"])
        self.assertTrue(mapping[0.0].endswith("sheet_01.png"))
        self.assertTrue(mapping[60.0].endswith("sheet_02.png"))
        self.assertTrue(mapping[124.0].endswith("sheet_03.png"))

    def test_compose_video_defaults_dry_true_and_grid_sheet_maker_streams(self):
        import inspect
        import tempfile
        from pathlib import Path
        from PIL import Image
        from vidkit.qa import GridSheetMaker
        self.assertTrue(inspect.signature(compose_video).parameters["dry"].default)
        calls = []
        class FakeGrabber:
            def grab_many(self, path, times, width):
                calls.append(len(times))
                return [None if t == 2.0 else Image.new("RGB", (8, 8), (10, 20, 30)) for t in times]
        with tempfile.TemporaryDirectory() as tmp:
            sheets = GridSheetMaker(FakeGrabber(), tile=8, columns=2, per_sheet=2).make(
                Path("v.mkv"), [0.0, 1.0, 2.0, 3.0, 4.0], Path(tmp))
        self.assertEqual(calls, [2, 2, 1])
        self.assertEqual(len(sheets.pages), 3)
        self.assertEqual(sheets.skipped, (2.0,))
