"""Regression/architecture guard: FFmpeg/ffprobe verbosity and AAC bitrate live only in ffmpeg_args.py (EPIC-062)."""
from __future__ import annotations

import ast
import unittest
from pathlib import Path

MEDIA_IMPL = Path(__file__).resolve().parents[3] / "vidkit" / "media" / "impl"
SOURCE_OF_TRUTH = "ffmpeg_args.py"
FORBIDDEN_FLAGS = {"-loglevel", "-v", "-b:a"}


def _violations() -> list[tuple[str, int, str]]:
    found: list[tuple[str, int, str]] = []
    for path in sorted(MEDIA_IMPL.glob("*.py")):
        if path.name == SOURCE_OF_TRUTH:
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, (ast.List, ast.Tuple)):
                for elt in node.elts:
                    if isinstance(elt, ast.Constant) and isinstance(elt.value, str) and elt.value in FORBIDDEN_FLAGS:
                        found.append((path.name, node.lineno, elt.value))
    return found


class TestFfmpegSingleSource(unittest.TestCase):
    def test_no_raw_ffmpeg_loglevel_or_audio_bitrate_outside_ffmpeg_args(self):
        """EPIC-062: keep FFmpeg/ffprobe verbosity and AAC bitrate flags centralized in ffmpeg_args.py."""
        self.assertEqual(
            _violations(),
            [],
            "use ffmpeg_base_args / ffprobe_base_args / audio_codec_args from ffmpeg_args.py instead of raw flags",
        )
