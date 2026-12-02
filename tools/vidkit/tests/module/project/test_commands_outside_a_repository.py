"""Module tests: `video-sound` and `video-frame` outside a repository report an error instead of a traceback (TASK-024; finding F-05 of the EPIC-034 review, 2026-12-01)."""
from __future__ import annotations

import argparse
import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from vidkit.project import JsonReporter
from vidkit.project.impl.video_frame_cli import add_frame_arguments, run_video_frame
from vidkit.project.impl.video_sound_cli import add_sound_arguments, run_video_sound


class TestOutsideARepository(unittest.TestCase):
    def run_command(self, adder, runner, extra=()):
        with tempfile.TemporaryDirectory() as tmp:
            parser = argparse.ArgumentParser()
            adder(parser)
            reporter = JsonReporter()
            with contextlib.redirect_stderr(io.StringIO()):
                code = runner(parser.parse_args([tmp, *extra]), reporter=reporter)
        return code, reporter.envelope("x", code)

    def test_video_sound_outside_a_repository_is_a_reported_error(self):
        """VK-110, TASK-024: exit 1 and an `error` naming the fix (`--repo`), not a traceback."""
        code, out = self.run_command(add_sound_arguments, run_video_sound)
        self.assertEqual((code, out["status"]), (1, "error"))
        self.assertIn("--repo", out["error"]["fix"])

    def test_video_frame_outside_a_repository_is_a_reported_error(self):
        """VK-106, TASK-024: the same for `video-frame`."""
        code, out = self.run_command(add_frame_arguments, run_video_frame, ("--at", "1"))
        self.assertEqual((code, out["status"]), (1, "error"))
        self.assertIn("--repo", out["error"]["fix"])


if __name__ == "__main__":
    unittest.main()
