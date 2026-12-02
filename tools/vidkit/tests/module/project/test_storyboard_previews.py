"""The frame a beat preview draws (D-188 §3.1, VK-102)."""
from __future__ import annotations

import unittest
from pathlib import Path
from types import SimpleNamespace

from vidkit.core import VidkitError
from vidkit.project.impl.scene_includes import resolve_includes
from vidkit.project.impl.storyboard_previews import _middle_frame


class TestPreviewFrame(unittest.TestCase):
    """VK-102: the preview is the middle of the pure range, after the join that leads into the beat."""

    def test_the_middle_skips_the_join_and_falls_back_to_the_slot(self):
        video = SimpleNamespace(slots=[SimpleNamespace(start=0, frames=100), SimpleNamespace(start=100, frames=60), SimpleNamespace(start=160, frames=8)],
                                joins=[SimpleNamespace(frames=10), SimpleNamespace(frames=8)])
        self.assertEqual(_middle_frame(video, 0), 50)
        self.assertEqual(_middle_frame(video, 1), 100 + 10 + 25)
        self.assertEqual(_middle_frame(video, 2), 160 + 4)

    def test_regression_a_scene_file_that_is_a_list_is_a_reported_error(self):
        """A `scenes.json` holding a list stopped every command with a raw AttributeError (D-070 review of EPIC-033B, 2026-11-29)."""
        with self.assertRaisesRegex(VidkitError, "JSON object"):
            resolve_includes([], Path("scenes.json"))
