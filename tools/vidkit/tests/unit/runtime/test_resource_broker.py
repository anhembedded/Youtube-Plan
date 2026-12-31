"""Profile matrix, platform parser, broker RAII, and segmented encode tests (EPIC-061)."""
from __future__ import annotations

import subprocess
import tempfile
import unittest
import wave
from pathlib import Path

from vidkit.core import Composition, SubtitleTrack
from vidkit.media import SegmentedFfmpegEncoder, StemAccumulatorMixer, aligned_segment_frames
from vidkit.project.impl.runtime import workers_for
from vidkit.runtime import (
    DefaultHostProbe,
    HostCapacity,
    HostResourceBroker,
    HostResourceProbe,
    LinuxCgroupProbe,
    NvidiaSmiGpuProbe,
    StandardAllocationPolicy,
    WorkloadSpec,
)
from vidkit.runtime.impl.probes import parse_cgroup_v2_remaining, parse_meminfo

MIB = 1024 * 1024
GIB = 1024 * MIB


class _FakeProbe(HostResourceProbe):
    def __init__(self, cap: HostCapacity) -> None:
        self._cap = cap

    def snapshot(self) -> HostCapacity:
        return self._cap


class TestResourceBrokerAndSegments(unittest.TestCase):
    def test_profile_matrix_8_16_32_gb(self):
        spec = WorkloadSpec("video_render", 120 * MIB, 35 * MIB, wants_gpu=False, max_workers_cap=8)
        a8 = HostResourceBroker(_FakeProbe(HostCapacity("windows", 8, 8 * GIB, 700 * MIB))).allocate(spec)
        a16 = HostResourceBroker(_FakeProbe(HostCapacity("windows", 8, 16 * GIB, 6 * GIB))).allocate(spec)
        a32 = HostResourceBroker(_FakeProbe(HostCapacity("linux", 16, 32 * GIB, 20 * GIB))).allocate(spec)
        self.assertEqual((a8.workers, a8.segment_seconds, a8.chunk_seconds), (1, 300.0, 15.0))
        self.assertIn("emergency floor", a8.reason)
        self.assertTrue(2 <= a16.workers <= 8 and a16.segment_seconds == 600.0)
        self.assertTrue(a32.workers >= 4 and a32.segment_seconds is None)

    def test_gpu_gating_and_session_cap(self):
        spec = WorkloadSpec("video_render", 120 * MIB, 35 * MIB, wants_gpu=True, max_workers_cap=8)
        gpu_cap = HostCapacity("windows", 16, 32 * GIB, 20 * GIB, "RTX 4070", 8 * GIB, 2)
        cpu_cap = HostCapacity("linux", 16, 32 * GIB, 20 * GIB, None, 0, 0)
        a_gpu = HostResourceBroker(_FakeProbe(gpu_cap)).allocate(spec)
        a_cpu = HostResourceBroker(_FakeProbe(cpu_cap)).allocate(spec)
        self.assertTrue(a_gpu.use_gpu and a_gpu.workers <= 2)
        self.assertFalse(a_cpu.use_gpu)

    def test_admit_raii_reserves_and_releases_on_error(self):
        broker = HostResourceBroker(_FakeProbe(HostCapacity("windows", 8, 16 * GIB, 2 * GIB)))
        spec = WorkloadSpec("video_render", 120 * MIB, 35 * MIB)
        try:
            with broker.admit(spec):
                self.assertGreater(broker.reserved_bytes, 0)
                raise RuntimeError("boom")
        except RuntimeError:
            pass
        self.assertEqual(broker.reserved_bytes, 0)

    def test_linux_meminfo_and_cgroup_v2_parsers(self):
        total, avail = parse_meminfo("MemTotal:       16384000 kB\nMemAvailable:    8192000 kB\n")
        self.assertEqual((total, avail), (16384000 * 1024, 8192000 * 1024))
        self.assertIsNone(parse_cgroup_v2_remaining("max\n", "1024\n"))
        self.assertEqual(parse_cgroup_v2_remaining("4096\n", "1024\n"), 3072)
        self.assertEqual(parse_cgroup_v2_remaining("1024\n", "2048\n"), 0)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            mem = root / "meminfo"
            mem.write_text("MemTotal: 65536000 kB\nMemAvailable: 32768000 kB\n", encoding="utf-8")
            (root / "memory.max").write_text(str(4 * GIB), encoding="utf-8")
            (root / "memory.current").write_text(str(3 * GIB), encoding="utf-8")
            cap = LinuxCgroupProbe(mem, root).snapshot()
            self.assertEqual(cap.available_ram_bytes, GIB)

    def test_domain_wiring_uses_broker_limits(self):
        low = HostResourceBroker(_FakeProbe(HostCapacity("windows", 8, 8 * GIB, 700 * MIB)))
        self.assertEqual(workers_for(8, None, broker=low), 1)
        alloc = low.allocate(WorkloadSpec("audio_mix", 40 * MIB, 12 * MIB, max_workers_cap=4))
        mixer = StemAccumulatorMixer(chunk_seconds=alloc.chunk_seconds, max_workers=alloc.workers)
        self.assertEqual((mixer._chunk_seconds, mixer._workers), (15.0, 1))
        live = DefaultHostProbe().snapshot()
        self.assertGreater(live.total_ram_bytes, 0)
        self.assertGreaterEqual(live.cpu_cores, 1)

    def test_make_encoder_selects_segmented_by_broker_profile(self):
        import argparse
        from vidkit.media import EncodeProfile, FfmpegEncoder
        from vidkit.project.impl.encoder_choice import make_encoder
        low = HostResourceBroker(_FakeProbe(HostCapacity("windows", 8, 8 * GIB, 700 * MIB)))
        high = HostResourceBroker(_FakeProbe(HostCapacity("linux", 16, 32 * GIB, 20 * GIB)))
        args = argparse.Namespace(encoder="cpu")
        self.assertIsInstance(make_encoder(args, EncodeProfile.sample(), codec="libx264", broker=low), SegmentedFfmpegEncoder)
        self.assertIsInstance(make_encoder(args, EncodeProfile.sample(), codec="libx264", broker=high), FfmpegEncoder)

    def test_segmented_encode_real_ffmpeg_concat_parity(self):
        self.assertEqual(aligned_segment_frames(2.5, 10, 2.0), 20)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            audio = root / "a.wav"
            with wave.open(str(audio), "wb") as wf:
                wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(48000)
                wf.writeframes(b"\x00" * (48000 * 4 * 4))
            srt = root / "s.srt"
            srt.write_text("1\n00:00:00,000 --> 00:00:02,000\nhello\n", encoding="utf-8")
            out = root / "out.mkv"
            comp = Composition(64, 64, 10, 4.0)
            frames = (bytes([i % 255, 40, 80]) * (64 * 64) for i in range(40))
            sub = SubtitleTrack(srt, "vie", "Vietnamese", True)
            enc = SegmentedFfmpegEncoder(2.0, subtitle=sub)
            enc.encode(frames, comp, audio, out)
            self.assertTrue(out.is_file() and out.stat().st_size > 0)
            probe = subprocess.run(
                ["ffprobe", "-v", "error", "-count_frames", "-show_entries",
                 "stream=codec_type,nb_read_frames", "-of", "csv=p=0", str(out)],
                capture_output=True, text=True, check=True,
            ).stdout.strip().splitlines()
            types = {line.split(",")[0] for line in probe}
            self.assertEqual(types, {"video", "audio", "subtitle"})
            video_line = [l for l in probe if l.startswith("video,")][0]
            self.assertEqual(int(video_line.split(",")[1]), 40)
