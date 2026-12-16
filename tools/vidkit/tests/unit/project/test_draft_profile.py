"""Unit tests for the draft profile: `--draft-fps` and `--safe-zone` become suffixes and limits of a render (VK-179, VK-182)."""
from __future__ import annotations

import argparse
import unittest
from dataclasses import dataclass

from vidkit.core import VidkitError
from vidkit.project.impl.render_adapters import add_draft_fps_argument, add_safe_zone_argument, render_profile, scaled_project


class TestDraftProfile(unittest.TestCase):
    def test_vk179_suffix_of_every_draft_combination_and_a_delivery_has_none(self):
        """VK-179: a draft marks every file with its own suffix, so none can be taken for a delivery."""
        self.assertEqual([render_profile("sample", s, f).suffix for s, f in ((1.0, None), (0.5, None), (1.0, 1), (0.5, 1))], ["", "_draft", "_draft1fps", "_draft_1fps"])
        self.assertTrue(render_profile("sample").delivers)
        self.assertFalse(render_profile("sample", draft_fps=1).delivers)

    def test_vk179_draft_fps_is_only_for_a_sample_and_a_whole_number_of_1_or_more(self):
        """VK-179: `--draft-fps` with `--quality final` or `preview`, or below 1, or fractional, is an error that says how to fix it."""
        for quality, fps in (("final", 1), ("preview", 1), ("sample", 0), ("sample", -2), ("sample", 1.5), ("sample", True)):
            with self.assertRaises(VidkitError, msg=(quality, fps)) as caught:
                render_profile(quality, draft_fps=fps)
            self.assertTrue(caught.exception.fix)

    def test_vk179_scaled_project_sets_the_rate_and_keeps_the_size(self):
        """VK-179: the frame rate becomes N and the frame size stays; a rate above the project's is refused."""
        project = _Project(1080, 1920, 30)
        got = scaled_project(project, 1.0, "sample", 1)
        self.assertEqual((got.fps, got.width, got.height), (1, 1080, 1920))
        with self.assertRaises(VidkitError) as caught:
            scaled_project(project, 1.0, "sample", 31)
        self.assertIn("30", caught.exception.fix)

    def test_vk182_safe_zone_adds_a_suffix_to_every_quality_and_never_delivers(self):
        """VK-182: the zone overlay marks the file (`_zones`) at every quality, also after the other draft marks."""
        self.assertEqual([render_profile(q, safe_zone=True).suffix for q in ("sample", "final", "preview")], ["_zones", "_zones", "_preview_zones"])
        self.assertEqual(render_profile("sample", 0.5, 1, True).suffix, "_draft_1fps_zones")
        self.assertFalse(render_profile("final", safe_zone=True).delivers)

    def test_vk179_vk182_the_flags_are_on_the_command_line(self):
        """VK-179, VK-182: `--draft-fps N` and `--safe-zone` parse; both are off by default."""
        parser = argparse.ArgumentParser()
        add_draft_fps_argument(parser)
        add_safe_zone_argument(parser)
        self.assertEqual((parser.parse_args([]).draft_fps, parser.parse_args([]).safe_zone), (None, False))
        got = parser.parse_args(["--draft-fps", "1", "--safe-zone"])
        self.assertEqual((got.draft_fps, got.safe_zone), (1, True))

    def test_vk179_a_draft_rate_does_not_fail_the_review_on_rows_that_need_every_frame(self):
        """VK-179: at a draft rate black/frozen/flash rows (VI-1..3) are reported, not failed; any other FLAG still fails."""
        from types import SimpleNamespace as NS
        from vidkit.project.impl.video_make_cli import _review_exit
        rows = (NS(id="VI-1", verdict="FLAG"), NS(id="VI-2", verdict="FLAG"))
        self.assertEqual(_review_exit(NS(rows=rows, exit_code=1), NS(draft_fps=1), None), 0)
        self.assertEqual(_review_exit(NS(rows=rows + (NS(id="AU-1", verdict="FLAG"),), exit_code=1), NS(draft_fps=1), None), 1)
        self.assertEqual(_review_exit(NS(rows=rows, exit_code=1), NS(draft_fps=None), None), 1)


@dataclass(frozen=True)
class _Project:
    """The three fields `scaled_project` reads and replaces."""
    width: int
    height: int
    fps: int


if __name__ == "__main__":
    unittest.main()
