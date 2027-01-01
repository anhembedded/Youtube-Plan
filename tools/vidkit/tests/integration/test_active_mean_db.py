"""Integration test verifying FfmpegLevelMeter.active_mean_db ignores silence padding."""
from __future__ import annotations

import array
import math
import os
import tempfile
import unittest
import wave
from pathlib import Path

from vidkit.media import FfmpegLevelMeter


@unittest.skipIf(os.environ.get("VIDKIT_SKIP_MEDIA") == "1", "VIDKIT_SKIP_MEDIA=1")
class TestActiveMeanDb(unittest.TestCase):
    def test_active_mean_db_ignores_silence_padding_on_real_ffmpeg(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "sparse.wav"
            burst = [int(0.25 * 32767 * math.sin(2.0 * math.pi * 440.0 * i / 16000)) for i in range(1600)]  # 0.1 s burst
            padded = burst + [0] * (16000 * 2)  # 2.0 s silence padding
            with wave.open(str(p), "wb") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(16000)
                wf.writeframes(array.array("h", padded).tobytes())
            meter = FfmpegLevelMeter()
            raw_mean = meter.mean_db(p)
            active_mean = meter.active_mean_db(p)
            self.assertLess(raw_mean, -24.0)
            self.assertGreater(active_mean, raw_mean + 8.0)
