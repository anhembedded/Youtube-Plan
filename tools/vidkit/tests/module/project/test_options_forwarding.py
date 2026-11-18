"""Reflection tests ensuring MakeOptions forwards all applicable fields (EPIC-016C, CR-3)."""
from __future__ import annotations

import dataclasses
from pathlib import Path
import unittest

from vidkit.project.models.options import BuildOptions, MakeOptions, ReviewOptions, SubtitlesOptions


class TestOptionsForwarding(unittest.TestCase):
    """Fail when an option of a sub-command is missing or dropped by MakeOptions."""

    def test_make_options_forwards_all_shared_fields_to_build_options(self):
        """CR-3: Every field shared between BuildOptions and MakeOptions is forwarded."""
        build_fields = {f.name: f.type for f in dataclasses.fields(BuildOptions)}
        make_fields = {f.name: f.type for f in dataclasses.fields(MakeOptions)}

        # Every field in BuildOptions except command-specific 'lint_only' must exist on MakeOptions
        for name in build_fields:
            if name == "lint_only":
                continue
            self.assertIn(name, make_fields, f"MakeOptions is missing field '{name}' from BuildOptions")

        sample_opts = MakeOptions(
            folder=Path("my/folder"),
            quality="final",
            encoder="nvenc",
            accel="fast",
            workers=6,
            accept=True,
            no_sheets=True,
            clips=Path("clips/dir"),
            longest_pauses=("SC-1", "SC-3"),
            repo=Path("repo/root"),
        )
        b_opts = sample_opts.to_build_options(lint_only=True)
        self.assertEqual(b_opts.folder, sample_opts.folder)
        self.assertEqual(b_opts.quality, "final")
        self.assertEqual(b_opts.encoder, "nvenc")
        self.assertEqual(b_opts.accel, "fast")
        self.assertEqual(b_opts.workers, 6)
        self.assertEqual(b_opts.repo, Path("repo/root"))
        self.assertTrue(b_opts.lint_only)

    def test_make_options_forwards_all_shared_fields_to_subtitles_options(self):
        """CR-3: MakeOptions forwards subtitle options."""
        sample_opts = MakeOptions(
            folder=Path("my/folder"),
            accept=True,
            clips=Path("clips/dir"),
            longest_pauses=("SC-1",),
            repo=Path("repo/root"),
        )
        s_opts = sample_opts.to_subtitles_options()
        self.assertEqual(s_opts.folder, sample_opts.folder)
        self.assertTrue(s_opts.accept)
        self.assertEqual(s_opts.clips, Path("clips/dir"))
        self.assertEqual(s_opts.longest_pauses, ("SC-1",))
        self.assertEqual(s_opts.repo, Path("repo/root"))

    def test_make_options_forwards_all_shared_fields_to_review_options(self):
        """CR-3: MakeOptions forwards review options."""
        sample_opts = MakeOptions(
            folder=Path("my/folder"),
            no_sheets=True,
            repo=Path("repo/root"),
        )
        video = Path("my/folder/out.mp4")
        r_opts = sample_opts.to_review_options(video, out=Path("sheets/out"))
        self.assertEqual(r_opts.video, video)
        self.assertEqual(r_opts.out, Path("sheets/out"))
        self.assertTrue(r_opts.no_sheets)
        self.assertEqual(r_opts.repo, Path("repo/root"))
