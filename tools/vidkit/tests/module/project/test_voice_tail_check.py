"""Tests for LINT-VOICE-TAIL warning on abruptly truncated voice WAV clips."""
from __future__ import annotations

import array
import math
import tempfile
import unittest
import wave
from pathlib import Path
from types import SimpleNamespace

from vidkit.project.impl.voice_tail_check import TAIL_RMS_THRESHOLD, voice_tail_findings, wav_tail_rms
from vidkit.timeline import EditClip, EditTime, EditTrack, PlacedClip


def _write_wav(path: Path, samples: list[int], rate: int = 48000, channels: int = 1, sampwidth: int = 2) -> Path:
    arr = array.array("h", samples)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(channels)
        wf.setsampwidth(sampwidth)
        wf.setframerate(rate)
        wf.writeframes(arr.tobytes() if sampwidth == 2 else b"\x00" * (len(samples) * sampwidth))
    return path


class TestVoiceTailCheck(unittest.TestCase):
    def test_clean_ending_passes_and_abrupt_ending_warns_with_real_edit_models(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            tone = [int(0.25 * 32767 * math.sin(2.0 * math.pi * 440.0 * i / 48000)) for i in range(4800)]
            clean = _write_wav(root / "clean.wav", tone + [0] * 4800)
            abrupt = _write_wav(root / "abrupt.wav", tone)
            stereo = _write_wav(root / "stereo.wav", [v for s in tone for v in (s, s)], channels=2)
            self.assertLess(wav_tail_rms(clean), TAIL_RMS_THRESHOLD)
            self.assertGreater(wav_tail_rms(abrupt), TAIL_RMS_THRESHOLD)
            self.assertGreater(wav_tail_rms(stereo), TAIL_RMS_THRESHOLD)
            track = EditTrack("voice", "voice", (
                EditClip("T001", "voice", start=EditTime(seconds=0.0), audio="clean.wav"),
                EditClip("T002", "voice", start=EditTime(seconds=5.0), audio="abrupt.wav"),
            ))
            spec = SimpleNamespace(tracks=(track,))
            placed = (PlacedClip("T001", 0.0, 2.0), PlacedClip("T002", 5.0, 5.1))
            built = SimpleNamespace(plan=(spec, placed, {}))
            project = SimpleNamespace(script=root / "timeline.json", folder=root)
            findings = voice_tail_findings(built, project)
            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0].code, "LINT-VOICE-TAIL")
            self.assertEqual(findings[0].severity, "warning")
            self.assertEqual(findings[0].scene, "T002")
            self.assertEqual(findings[0].second, 5.0)

    def test_missing_corrupt_non16bit_or_mock_inputs_return_empty(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            corrupt = root / "bad.wav"
            corrupt.write_bytes(b"not a wav")
            mp3 = root / "voice.mp3"
            mp3.write_bytes(b"ID3")
            wav24 = _write_wav(root / "w24.wav", [0, 0, 0], sampwidth=3)
            self.assertIsNone(wav_tail_rms(corrupt))
            self.assertIsNone(wav_tail_rms(mp3))
            self.assertIsNone(wav_tail_rms(wav24))
        self.assertEqual(voice_tail_findings(None, None), [])
        self.assertEqual(voice_tail_findings(SimpleNamespace(), SimpleNamespace()), [])
        self.assertIsNone(wav_tail_rms(Path("missing.wav")))
