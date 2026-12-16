"""Regression: a 1 frame a second file was read as 2 fps and failed `FACT-FPS` (EPIC-051C, VK-179)."""
from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

from vidkit.media import FfprobeProbe


class TestRegressionDraftFps(unittest.TestCase):
    def test_regression_probe_fps_mkv_1fps(self):
        """Incident, EPIC-051C 2026-12-16: ffprobe reports `r_frame_rate=2/1` for a Matroska file of 1 frame a second (and `avg_frame_rate=1/1`); `FfprobeProbe` must read 1, or every `--draft-fps 1` build fails its own file check."""
        with tempfile.TemporaryDirectory() as tmp:
            for fps in (1, 2, 30):
                video = Path(tmp) / f"v{fps}.mkv"
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"color=c=red:s=64x64:r={fps}:d=5", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(video)], check=True)
                self.assertEqual(FfprobeProbe().facts(video).fps, float(fps), fps)


if __name__ == "__main__":
    unittest.main()
