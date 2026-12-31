"""Integration test verifying `run_video_make` uses `make_sound_mixer()` (TASK-047)."""
from __future__ import annotations

import argparse
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from vidkit.media import FfmpegSoundMixer, StemAccumulatorMixer
from vidkit.project.impl import video_make_cli


class TestVideoMakeMixerWiring(unittest.TestCase):
    def _capture_mixer(self, env: dict[str, str]):
        captured = {}

        class CapturingBuild:
            def __init__(self, project_loader, pack_loader, reporter, renderer, probe, sound_mixer, *args, **kwargs):
                captured["mixer"] = sound_mixer

            def run(self, opts):
                return 0

        class DummyMake:
            def __init__(self, **kwargs):
                pass

            def run(self, opts):
                return 0

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            args = argparse.Namespace(folder=root, repo=root, workers=1, json=False)
            with mock.patch.dict(os.environ, env, clear=False), \
                 mock.patch.object(video_make_cli, "StandardBuildCommand", CapturingBuild), \
                 mock.patch.object(video_make_cli, "StandardMakeCommand", DummyMake):
                rc = video_make_cli.run_video_make(args)
        self.assertEqual(rc, 0)
        return captured["mixer"]

    def test_video_make_uses_stem_mixer_pocket_eq_and_export_stems(self):
        with tempfile.TemporaryDirectory() as stems_dir:
            mixer = self._capture_mixer({
                "VIDKIT_MIXER": "auto",
                "VIDKIT_POCKET_EQ": "1",
                "VIDKIT_EXPORT_STEMS": stems_dir,
            })
            self.assertIsInstance(mixer, StemAccumulatorMixer)
            self.assertTrue(mixer._pocket_eq)
            self.assertEqual(mixer._export_stems_dir, Path(stems_dir))

    def test_video_make_respects_ffmpeg_override(self):
        mixer = self._capture_mixer({"VIDKIT_MIXER": "ffmpeg", "VIDKIT_EXPORT_STEMS": ""})
        self.assertIsInstance(mixer, FfmpegSoundMixer)
