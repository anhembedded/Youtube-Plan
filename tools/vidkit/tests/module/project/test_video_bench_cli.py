"""Module tests for the `video-bench` command (VK-79, EPIC-016A)."""
from __future__ import annotations

import argparse
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from vidkit.project import main
from vidkit.project.impl.video_bench_cli import run_video_bench


class TestVideoBenchCli(unittest.TestCase):
    """VK-79: Tests for the video-bench CLI."""
    def _sample_folder(self) -> tuple[Path, Path]:
        repo = Path(__file__).resolve().parents[5]
        sample_repo = repo / "tools" / "vidkit" / "examples" / "sample-video"
        folder = sample_repo / "Docs" / "Niches" / "DEMO_Sample" / "Videos" / "hello-object-2026" / "produce" / "VP-901_en"
        return sample_repo, folder

    def test_bench_profile_only_outputs_markdown_without_polluting_project_folder(self) -> None:
        sample_repo, folder = self._sample_folder()
        if not folder.is_dir() or not (folder.parents[1] / "clips" / "subtitles.srt").is_file():
            self.skipTest("sample video inputs not prepared")

        files_before = set(folder.glob("**/*"))
        buf = io.StringIO()
        args = argparse.Namespace(
            folder=folder,
            workers=1,
            sweep_workers=None,
            every_k=2,
            override_size="540x960",
            override_fps=15,
            format="markdown",
            json_out=None,
            profile_only=True,
            repo=sample_repo,
            encoder="cpu",
            accel="pillow",
        )
        with redirect_stdout(buf):
            code = run_video_bench(args, workers=1)

        self.assertEqual(code, 0)
        output = buf.getvalue()
        self.assertIn("Benchmark Report", output)
        self.assertIn("Total Frame Draw", output)
        self.assertIn("RGB + Bytes Convert", output)

        files_after = set(folder.glob("**/*"))
        self.assertEqual(files_before, files_after, "bench must not create files in project folder")

    def test_bench_json_format_and_json_out(self) -> None:
        sample_repo, folder = self._sample_folder()
        if not folder.is_dir() or not (folder.parents[1] / "clips" / "subtitles.srt").is_file():
            self.skipTest("sample video inputs not prepared")

        with tempfile.TemporaryDirectory() as tmp_dir:
            json_out_path = Path(tmp_dir) / "bench.json"
            buf = io.StringIO()
            args = argparse.Namespace(
                folder=folder,
                workers=1,
                sweep_workers=None,
                every_k=5,
                override_size=None,
                override_fps=None,
                format="json",
                json_out=json_out_path,
                profile_only=True,
                repo=sample_repo,
                encoder="cpu",
                accel="pillow",
            )
            with redirect_stdout(buf):
                code = run_video_bench(args, workers=1)

            self.assertEqual(code, 0)
            data = json.loads(buf.getvalue())
            self.assertIn("profile", data)
            self.assertIn("draw_avg_ms", data["profile"])
            self.assertTrue(json_out_path.is_file())
            data_file = json.loads(json_out_path.read_text(encoding="utf-8"))
            self.assertEqual(data, data_file)


if __name__ == "__main__":
    unittest.main()
