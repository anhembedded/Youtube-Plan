"""Integration test verifying BT.709 color metadata survives real FFmpeg encode (TASK-048, F-04)."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from vidkit.core import Composition
from vidkit.media import EncodeProfile, FfmpegCommandBuilder, FfmpegEncoder, SegmentedFfmpegEncoder


def _probe_color(path: Path) -> dict[str, str]:
    ffprobe = shutil.which("ffprobe")
    if ffprobe is None:
        raise AssertionError("ffprobe is required (set VIDKIT_SKIP_MEDIA=1 to skip)")
    cmd = [ffprobe, "-v", "error", "-select_streams", "v:0",
           "-show_entries", "stream=color_space,color_primaries,color_transfer,color_range",
           "-of", "json", path.as_posix()]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", check=True)
    return json.loads(r.stdout)["streams"][0]


def _solid_frames(comp: Composition):
    raw = bytes((64, 128, 192)) * (comp.width * comp.height)
    for _ in range(comp.frames):
        yield raw


@unittest.skipIf(os.environ.get("VIDKIT_SKIP_MEDIA") == "1", "VIDKIT_SKIP_MEDIA=1")
class TestBt709ColorTags(unittest.TestCase):
    def test_ffmpeg_encoder_preserves_all_bt709_tags_libx264(self):
        comp = Composition(160, 90, 10, 1.0)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out.mkv"
            FfmpegEncoder(profile=EncodeProfile.sample(), builder=FfmpegCommandBuilder("libx264")).encode(_solid_frames(comp), comp, None, out)
            tags = _probe_color(out)
        self.assertEqual(tags.get("color_space"), "bt709")
        self.assertEqual(tags.get("color_primaries"), "bt709")
        self.assertEqual(tags.get("color_transfer"), "bt709")
        self.assertEqual(tags.get("color_range"), "tv")

    def test_segmented_encoder_preserves_all_bt709_tags_after_concat_copy(self):
        comp = Composition(160, 90, 10, 4.0)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "seg.mkv"
            enc = SegmentedFfmpegEncoder(segment_seconds=2.0, profile=EncodeProfile.sample(), codec="libx264")
            enc.encode(_solid_frames(comp), comp, None, out)
            tags = _probe_color(out)
        self.assertEqual(tags.get("color_space"), "bt709")
        self.assertEqual(tags.get("color_primaries"), "bt709")
        self.assertEqual(tags.get("color_transfer"), "bt709")
        self.assertEqual(tags.get("color_range"), "tv")
