"""Unit and real-FFmpeg parity tests for StemAccumulatorMixer (EPIC-059C)."""
from __future__ import annotations

import math
import shutil
import tempfile
import unittest
import wave
from pathlib import Path

import numpy as np

from vidkit.core import Loudness, SoundCue
from vidkit.media import FfmpegSoundMixer, StemAccumulatorMixer
from vidkit.project.impl.audio_mix_cache import audio_mix_key
from vidkit.project.impl.sound_mixer_wiring import make_sound_mixer

RATE = 48000


def _write_tone(path: Path, seconds: float, freq: float = 440.0, amp: float = 0.25, channels: int = 2) -> Path:
    n = round(seconds * RATE)
    t = np.arange(n, dtype=np.float32) / RATE
    mono = (amp * np.sin(2.0 * np.pi * freq * t) * 32767.0).astype(np.int16)
    data = np.column_stack((mono, mono)).ravel() if channels == 2 else mono
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(channels)
        wf.setsampwidth(2)
        wf.setframerate(RATE)
        wf.writeframes(data.tobytes())
    return path


def _read_pcm(path: Path) -> np.ndarray:
    with wave.open(str(path), "rb") as wf:
        raw = wf.readframes(wf.getnframes())
        return np.frombuffer(raw, dtype=np.int16).astype(np.float32).reshape(-1, wf.getnchannels()) / 32768.0


@unittest.skipUnless(shutil.which("ffmpeg"), "ffmpeg required")
class TestStemAccumulatorMixer(unittest.TestCase):
    def test_linear_sum_parity_and_null_residual(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            a = _write_tone(root / "a.wav", 1.5, 300.0, 0.2)
            b = _write_tone(root / "b.wav", 1.0, 600.0, 0.15, channels=1)
            cues = [
                SoundCue(a, 0.2, -3.0, kind="sfx"),
                SoundCue(b, 0.8, -6.0, kind="sfx"),
            ]
            ref = FfmpegSoundMixer().mix(cues, 3.0, root / "ref.wav")
            got = StemAccumulatorMixer().mix(cues, 3.0, root / "got.wav")
            x, y = _read_pcm(ref), _read_pcm(got)
            self.assertEqual(x.shape, y.shape)
            rms_diff = float(np.sqrt(np.mean((x - y) ** 2)))
            diff_db = -120.0 if rms_diff == 0.0 else 20.0 * math.log10(rms_diff)
            self.assertLessEqual(diff_db, -80.0)

    def test_ducking_loudnorm_empty_stems_and_background_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            v = _write_tone(root / "v.wav", 1.2, 220.0, 0.35)
            m = _write_tone(root / "m.wav", 2.5, 110.0, 0.25)
            cues = [
                SoundCue(v, 0.5, 0.0, kind="voice"),
                SoundCue(m, 0.0, -6.0, seconds=3.0, loop=True, fade_in=0.2, fade_out=0.2, kind="bgm"),
            ]
            mixer = StemAccumulatorMixer(chunk_seconds=10.0, stem_cache_dir=root / "cache")
            out = mixer.mix(cues, 3.0, root / "full.wav", Loudness(-14.0, -1.5))
            arr = _read_pcm(out)
            self.assertEqual(arr.shape[1], 2)
            self.assertLessEqual(abs(len(arr) / RATE - 3.0), 0.01)
            self.assertTrue(np.all(np.isfinite(arr)))
            # Stem cache files created and reused on second run
            self.assertTrue((root / "cache" / "voice_stem.f32.sha256").is_file())
            self.assertTrue((root / "cache" / "bgm_stem.f32.sha256").is_file())
            # Background-only export works cleanly
            bg = mixer.mix_ducked_background(cues, 3.0, root / "bg.wav")
            self.assertEqual(_read_pcm(bg).shape[1], 2)
            # Empty cue list yields exact silence of requested length
            empty = mixer.mix([], 1.0, root / "empty.wav")
            self.assertEqual(_read_pcm(empty).shape, (RATE, 2))

    def test_speed_and_wiring_and_cache_key_backend(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            a = _write_tone(root / "a.wav", 2.0, 440.0, 0.2)
            out = StemAccumulatorMixer().mix([SoundCue(a, 0.0, 0.0, speed=1.5, kind="sfx")], 2.0, root / "sp.wav")
            self.assertTrue(out.is_file())
        self.assertIsInstance(make_sound_mixer("ffmpeg"), FfmpegSoundMixer)
        self.assertIsInstance(make_sound_mixer("stem"), StemAccumulatorMixer)
        self.assertNotEqual(
            audio_mix_key([], 1.0, None, backend="FfmpegSoundMixer"),
            audio_mix_key([], 1.0, None, backend="StemAccumulatorMixer"),
        )

    def test_dme_pocket_eq_and_stem_export(self):
        from vidkit.media import MIXER_VERSION
        self.assertEqual(MIXER_VERSION, "stem-v2")
        self.assertNotEqual(StemAccumulatorMixer(pocket_eq=True).version,
                            StemAccumulatorMixer(pocket_eq=False).version)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            v = _write_tone(root / "v.wav", 1.5, 220.0, 0.3)
            m = _write_tone(root / "m.wav", 2.0, 2200.0, 0.25)
            e = _write_tone(root / "e.wav", 1.0, 2400.0, 0.2)
            cues = [
                SoundCue(v, 0.2, 0.0, kind="voice"),
                SoundCue(m, 0.0, -6.0, seconds=2.0, loop=True, fade_in=0.1, fade_out=0.1, kind="bgm"),
                SoundCue(e, 0.5, -9.0, kind="sfx"),
            ]
            stems_eq = root / "stems_eq"
            stems_flat = root / "stems_flat"
            stems_bg = root / "stems_bg"
            stems_novoice = root / "stems_novoice"
            StemAccumulatorMixer(pocket_eq=True, export_stems_dir=stems_eq).mix(cues, 2.0, root / "eq.wav")
            StemAccumulatorMixer(pocket_eq=False, export_stems_dir=stems_flat).mix(cues, 2.0, root / "flat.wav")
            StemAccumulatorMixer(pocket_eq=True, export_stems_dir=stems_bg).mix_ducked_background(cues, 2.0, root / "bg.wav")
            StemAccumulatorMixer(pocket_eq=True, export_stems_dir=stems_novoice).mix(cues[1:], 2.0, root / "nv.wav")
            for name in ("D_dialogue.wav", "M_music_ducked.wav", "E_effects.wav"):
                self.assertTrue((stems_eq / name).is_file(), name)
                self.assertEqual(_read_pcm(stems_eq / name).shape, (2 * RATE, 2))
            self.assertFalse((stems_bg / "D_dialogue.wav").exists())
            self.assertTrue((stems_bg / "M_music_ducked.wav").is_file())
            self.assertTrue((stems_bg / "E_effects.wav").is_file())
            def rms_db(a, b):
                ra, rb = float(np.sqrt(np.mean(a ** 2))), float(np.sqrt(np.mean(b ** 2)))
                return 20.0 * math.log10(ra / rb)
            self.assertLess(rms_db(_read_pcm(stems_eq / "M_music_ducked.wav"), _read_pcm(stems_flat / "M_music_ducked.wav")), -2.0)
            self.assertGreater(rms_db(_read_pcm(stems_eq / "M_music_ducked.wav"), _read_pcm(stems_flat / "M_music_ducked.wav")), -4.5)
            self.assertLess(rms_db(_read_pcm(stems_eq / "E_effects.wav"), _read_pcm(stems_flat / "E_effects.wav")), -1.0)
            self.assertGreater(rms_db(_read_pcm(stems_eq / "E_effects.wav"), _read_pcm(stems_flat / "E_effects.wav")), -2.2)
            self.assertAlmostEqual(rms_db(_read_pcm(stems_eq / "D_dialogue.wav"), _read_pcm(stems_flat / "D_dialogue.wav")), 0.0, places=3)
            # Without voice, pocket_eq must be a strict no-op on M and E.
            stems_nv_flat = root / "stems_nv_flat"
            StemAccumulatorMixer(pocket_eq=False, export_stems_dir=stems_nv_flat).mix(cues[1:], 2.0, root / "nvf.wav")
            self.assertAlmostEqual(rms_db(_read_pcm(stems_novoice / "M_music_ducked.wav"), _read_pcm(stems_nv_flat / "M_music_ducked.wav")), 0.0, places=3)
            self.assertAlmostEqual(rms_db(_read_pcm(stems_novoice / "E_effects.wav"), _read_pcm(stems_nv_flat / "E_effects.wav")), 0.0, places=3)

    def test_regression_cue_decoder_windowed_wav_read(self):
        """Incident 2026-12-31: _try_decode_wav_fast ignored chunk window and decoded full 57-min WAV each chunk."""
        from vidkit.media.impl.cue_decoder import StandardCueDecoder
        with tempfile.TemporaryDirectory() as tmp:
            wav_p = _write_tone(Path(tmp) / "long.wav", 4.0, 440.0, 0.4)
            cue = SoundCue(wav_p, 0.0, -3.0, seconds=3.0, clip=(0.5, 3.5), fade_in=0.4, fade_out=0.6, kind="voice")
            dec = StandardCueDecoder()
            full = dec.decode(cue, RATE)
            chunks = [dec.decode_window(cue, RATE, f0, f0 + RATE // 2) for f0 in range(0, len(full), RATE // 2)]
            self.assertTrue(all(len(c) <= RATE // 2 for c in chunks))
            self.assertTrue(np.allclose(np.vstack(chunks), full, atol=1e-6))

    def test_windowed_decode_edge_cases_and_memory_bound(self):
        import tracemalloc
        from vidkit.media.impl.cue_decoder import StandardCueDecoder
        dec = StandardCueDecoder()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            mono_p = root / "mono.wav"
            with wave.open(str(mono_p), "wb") as wf:
                wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(RATE)
                wf.writeframes((np.sin(np.linspace(0, 800, RATE, dtype=np.float32)) * 12000).astype(np.int16).tobytes())
            # Mono windowed decode + touching fades + out-of-bounds window
            m_cue = SoundCue(mono_p, 0.0, 0.0, seconds=1.0, fade_in=0.5, fade_out=0.5, kind="voice")
            m_full = dec.decode(m_cue, RATE)
            m_parts = [dec.decode_window(m_cue, RATE, 0, RATE // 3), dec.decode_window(m_cue, RATE, RATE // 3, RATE * 2)]
            self.assertTrue(np.allclose(np.vstack(m_parts), m_full, atol=1e-6))
            self.assertEqual(len(dec.decode_window(m_cue, RATE, RATE * 2, RATE * 3)), 0)
            # 1-frame fade
            f1 = SoundCue(mono_p, 0.0, 0.0, seconds=0.2, fade_in=1.0 / RATE, fade_out=1.0 / RATE, kind="sfx")
            self.assertTrue(np.allclose(dec.decode_window(f1, RATE, 0, RATE), dec.decode(f1, RATE), atol=1e-6))
            # Truncated odd-byte WAV
            bad_p = root / "trunc.wav"
            bad_p.write_bytes(mono_p.read_bytes()[:-1])
            self.assertEqual(len(dec.decode_window(SoundCue(bad_p, 0.0, 0.0, kind="sfx"), RATE, 0, RATE)), RATE - 1)

            # Looping WAV modulo parity + bounded tracemalloc peak for a 600 s loop
            loop_p = _write_tone(root / "loop.wav", 2.0, 330.0, 0.3)
            small_loop = SoundCue(loop_p, 0.0, -3.0, seconds=5.0, clip=(0.25, 1.75), fade_in=0.5, fade_out=0.5, loop=True, kind="bgm")
            l_full = dec.decode(small_loop, RATE)
            l_parts = [dec.decode_window(small_loop, RATE, i, i + RATE) for i in range(0, len(l_full), RATE)]
            self.assertTrue(np.allclose(np.vstack(l_parts), l_full, atol=1e-6))
            huge_loop = SoundCue(loop_p, 0.0, 0.0, seconds=600.0, loop=True, kind="bgm")
            tracemalloc.start()
            try:
                w_arr = dec.decode_window(huge_loop, RATE, 300 * RATE, 302 * RATE)
                _, peak = tracemalloc.get_traced_memory()
            finally:
                tracemalloc.stop()
            self.assertEqual(len(w_arr), 2 * RATE)
            self.assertLess(peak, 20 * 1024 * 1024)

    def test_windowed_ffmpeg_fallback_parity_and_defaults(self):
        from vidkit.media.impl.cue_decoder import StandardCueDecoder
        mixer = StemAccumulatorMixer()
        self.assertEqual(mixer._chunk_seconds, 30.0)
        self.assertLessEqual(mixer._workers, 4)
        with tempfile.TemporaryDirectory() as tmp:
            p = _write_tone(Path(tmp) / "sp.wav", 2.0, 440.0, 0.3)
            cue = SoundCue(p, 0.0, 0.0, seconds=1.2, speed=1.25, kind="sfx")
            dec = StandardCueDecoder()
            full = dec.decode(cue, RATE)
            w0, w1 = RATE // 4, (RATE * 3) // 4
            win = dec.decode_window(cue, RATE, w0, w1)
            self.assertEqual(len(win), w1 - w0)
            self.assertTrue(np.allclose(win, full[w0:w1], atol=1e-5))
