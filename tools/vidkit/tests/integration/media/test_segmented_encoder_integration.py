"""Real-FFmpeg integration tests for SegmentedFfmpegEncoder (EPIC-061F)."""
from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
import unittest
import wave
from pathlib import Path

from vidkit.core import Composition, SubtitleTrack
from vidkit.media import EncodeProfile, FfmpegEncoder, SegmentedFfmpegEncoder
from vidkit.project.impl.encoder_choice import make_encoder
from vidkit.runtime import HostCapacity, HostResourceBroker, HostResourceProbe

MIB = 1024 * 1024
GIB = 1024 * MIB


class _FakeProbe(HostResourceProbe):
    def __init__(self, cap: HostCapacity) -> None:
        self._cap = cap

    def snapshot(self) -> HostCapacity:
        return self._cap


def _write_wav(path: Path, seconds: float, rate: int = 48000) -> None:
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(rate)
        wf.writeframes(b"\x00" * (round(seconds * rate) * 4))


def _probe_json(path: Path) -> dict:
    raw = subprocess.check_output(
        ["ffprobe", "-v", "error", "-count_frames", "-show_format", "-show_streams", "-of", "json", str(path)],
        text=True,
    )
    return json.loads(raw)


class TestSegmentedEncoderIntegration(unittest.TestCase):
    def test_odd_tail_segment_seam_audio_srt_and_dispositions(self):
        """53 frames (20 + 20 + 13 odd tail) concat losslessly with exact count, duration, monotonic PTS, and SRT."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            seg_dir = root / "segs"
            audio = root / "mix.wav"
            _write_wav(audio, 5.3)
            srt = root / "subs.srt"
            srt.write_text("1\n00:00:00,000 --> 00:00:02,500\nXin chào\n\n2\n00:00:03,000 --> 00:00:05,000\nĐoạn cuối\n", encoding="utf-8")
            out = root / "final.mkv"
            comp = Composition(96, 64, 10, 5.3)
            frames = (bytes([(i * 5) % 256, (i * 3) % 256, 80]) * (96 * 64) for i in range(53))
            sub = SubtitleTrack(srt, "vie", "Vietnamese", True)
            SegmentedFfmpegEncoder(2.0, subtitle=sub, zones=((8, 8, 20, 12),), segment_dir=seg_dir).encode(frames, comp, audio, out)

            self.assertEqual(sorted(p.name for p in seg_dir.glob("*.mkv")), ["seg_0000.mkv", "seg_0001.mkv", "seg_0002.mkv"])
            self.assertEqual(list(seg_dir.glob("*.part.mkv")), [])

            info = _probe_json(out)
            by_type = {s["codec_type"]: s for s in info["streams"]}
            self.assertEqual(set(by_type), {"video", "audio", "subtitle"})
            self.assertEqual(int(by_type["video"]["nb_read_frames"]), 53)
            self.assertAlmostEqual(float(info["format"]["duration"]), 5.3, delta=0.15)
            self.assertEqual(by_type["subtitle"].get("tags", {}).get("language"), "vie")
            self.assertEqual(by_type["subtitle"].get("disposition", {}).get("default"), 1)

            pts_raw = subprocess.check_output(
                ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "frame=pts_time", "-of", "csv=p=0", str(out)],
                text=True,
            ).splitlines()
            pts = [float(x.split(",")[0]) for x in pts_raw if x.strip()]
            self.assertEqual(len(pts), 53)
            self.assertTrue(all(b > a for a, b in zip(pts, pts[1:])), "video PTS must stay strictly monotonic across seams")

            extracted = subprocess.check_output(
                ["ffmpeg", "-v", "error", "-i", str(out), "-map", "0:s:0", "-f", "srt", "pipe:1"],
                text=True, encoding="utf-8",
            )
            self.assertIn("Xin chào", extracted)
            self.assertIn("Đoạn cuối", extracted)

    def test_single_shot_fallback_and_make_encoder_wiring(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            audio = root / "a.wav"
            _write_wav(audio, 2.0)
            out_single = root / "single.mkv"
            comp = Composition(64, 64, 10, 2.0)
            frames = (bytes([i * 10 % 256, 40, 80]) * (64 * 64) for i in range(20))
            SegmentedFfmpegEncoder(None).encode(frames, comp, audio, out_single)
            info = _probe_json(out_single)
            v = [s for s in info["streams"] if s["codec_type"] == "video"][0]
            self.assertEqual(int(v["nb_read_frames"]), 20)

            low = HostResourceBroker(_FakeProbe(HostCapacity("windows", 8, 8 * GIB, 700 * MIB)))
            high = HostResourceBroker(_FakeProbe(HostCapacity("linux", 16, 32 * GIB, 20 * GIB)))
            args = argparse.Namespace(encoder="cpu")
            self.assertIsInstance(make_encoder(args, EncodeProfile.sample(), codec="libx264", broker=low), SegmentedFfmpegEncoder)
            self.assertIsInstance(make_encoder(args, EncodeProfile.sample(), codec="libx264", broker=high), FfmpegEncoder)

    def test_resume_skips_completed_segments_and_einval_surfaces_stderr(self):
        """Regression (task-4566): keep completed segments resumable and do not swallow stderr on Windows EINVAL."""
        import errno
        from unittest import mock
        from vidkit.media import MediaError

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            seg_dir = root / "segs"
            audio = root / "a.wav"
            _write_wav(audio, 4.0)
            out = root / "resumed.mkv"
            comp = Composition(64, 64, 10, 4.0)
            make_frames = lambda: (bytes([i * 6 % 256, 30, 70]) * (64 * 64) for i in range(40))
            SegmentedFfmpegEncoder(2.0, segment_dir=seg_dir).encode(make_frames(), comp, audio, out)
            seg0 = seg_dir / "seg_0000.mkv"
            mtime0 = seg0.stat().st_mtime_ns
            SegmentedFfmpegEncoder(2.0, segment_dir=seg_dir).encode(make_frames(), comp, audio, out)
            self.assertEqual(seg0.stat().st_mtime_ns, mtime0, "completed segment should be reused on resume")

            fake_proc = mock.MagicMock()
            fake_proc.stdin.write.side_effect = OSError(errno.EINVAL, "Invalid argument")
            fake_proc.stderr.read.return_value = b"simulated ENOMEM -12"
            fake_proc.wait.return_value = 0
            with mock.patch("vidkit.media.impl.ffmpeg_encoder.subprocess.Popen", return_value=fake_proc):
                with self.assertRaises(MediaError) as ctx:
                    FfmpegEncoder().encode(iter([b"\x00" * (64 * 64 * 3)]), Composition(64, 64, 10, 0.1), None, root / "x.mkv")
            self.assertIn("simulated ENOMEM -12", str(ctx.exception))
