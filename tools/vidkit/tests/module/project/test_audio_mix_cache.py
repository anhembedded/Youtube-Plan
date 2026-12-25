"""Tests for content-addressed audio mix caching (`audio_mix_cache.py`)."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from vidkit.core import Loudness, SoundCue
from vidkit.project.impl.audio_mix_cache import audio_mix_key, cached_mix


class _SpyMixer:
    def __init__(self) -> None:
        self.calls = 0

    def mix(self, cues, seconds, out, loudness=None):
        self.calls += 1
        Path(out).write_bytes(b"RIFFfakewav")
        return Path(out)


class TestAudioMixCache(unittest.TestCase):
    def test_hit_reuses_wav_and_gain_change_invalidates(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            voice = root / "v1.wav"
            voice.write_bytes(b"voice")
            out = root / "proj_mix.wav"
            mixer = _SpyMixer()
            cues = (SoundCue(voice, 0.0, 0.0, kind="voice"),)
            loud = Loudness(-14.0, -1.0)
            _, hit1 = cached_mix(mixer, cues, 2.0, out, loud)
            _, hit2 = cached_mix(mixer, cues, 2.0, out, loud)
            self.assertEqual((hit1, hit2, mixer.calls), (False, True, 1))
            changed = (SoundCue(voice, 0.0, -3.0, kind="voice"),)
            self.assertNotEqual(audio_mix_key(cues, 2.0, loud), audio_mix_key(changed, 2.0, loud))
            _, hit3 = cached_mix(mixer, changed, 2.0, out, loud)
            self.assertEqual((hit3, mixer.calls), (False, 2))

    def test_failed_mid_mix_clears_stale_sidecar(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            voice = root / "v1.wav"
            voice.write_bytes(b"voice")
            out = root / "proj_mix.wav"
            cues1 = (SoundCue(voice, 0.0, 0.0, kind="voice"),)
            cues2 = (SoundCue(voice, 0.0, -2.0, kind="voice"),)
            cached_mix(_SpyMixer(), cues1, 2.0, out, None)
            class FailingMixer:
                def mix(self, cues, seconds, target, loudness=None):
                    Path(target).write_bytes(b"partial")
                    raise RuntimeError("boom")
            with self.assertRaises(RuntimeError):
                cached_mix(FailingMixer(), cues2, 2.0, out, None)
            self.assertFalse(out.with_suffix(".wav.sha256").exists())
            _, hit = cached_mix(_SpyMixer(), cues1, 2.0, out, None)
            self.assertFalse(hit)
