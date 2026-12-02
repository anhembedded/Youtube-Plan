"""VK-139: the loudness envelope and the motion that follows it."""
import math
import struct
import tempfile
import unittest
import wave
from pathlib import Path

from vidkit.audio import EnvelopeSamples, WaveEnvelopeAnalyst
from vidkit.core import Span, VidkitError
from vidkit.project.impl.envelope_motion import EnvelopeMotion, react_motion


def write_wav(path: Path, parts: list[tuple[float, float]], rate: int = 8000) -> None:
    """`parts` is `(seconds, amplitude 0..1)` of a 440 Hz tone each."""
    frames = b"".join(struct.pack("<h", int(32000 * a * math.sin(2 * math.pi * 440 * i / rate))) for s, a in parts for i in range(int(s * rate)))
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(frames)


class _Scope:
    sound_start = 0.0

    def __init__(self, env) -> None:
        self.envelopes = {"voice": env} if env is not None else {}


class _Holder:
    def __init__(self, env) -> None:
        self._env = env

    def get(self):
        return self._env


class TestVk139Envelope(unittest.TestCase):
    def test_vk139_envelope_follows_a_synthetic_tone(self):
        """VK-139: a loud second then a quiet second then silence read as 1, 0.25 and 0."""
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "a.wav"
            write_wav(p, [(1.0, 1.0), (1.0, 0.25), (1.0, 0.0)])
            env = WaveEnvelopeAnalyst(0.05).envelope(p)
            self.assertAlmostEqual(env.at(0.5), 1.0, places=2)
            self.assertAlmostEqual(env.at(1.5), 0.25, places=2)
            self.assertEqual(env.at(2.5), 0.0)

    def test_vk139_silence_is_constant_zero(self):
        """VK-139: a silent file has no peak, so every value is 0 and nothing divides by zero."""
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "s.wav"
            write_wav(p, [(1.0, 0.0)])
            self.assertEqual(set(WaveEnvelopeAnalyst().envelope(p).values), {0.0})

    def test_vk139_same_file_same_values(self):
        """VK-139: the same audio always gives the same envelope."""
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "a.wav"
            write_wav(p, [(0.5, 0.8), (0.5, 0.2)])
            a = WaveEnvelopeAnalyst()
            self.assertEqual(a.envelope(p), a.envelope(p))

    def test_vk139_bad_file_names_the_fix(self):
        """VK-139: a file that is not a WAV gives an error with a fix."""
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "x.wav"
            p.write_bytes(b"nope")
            with self.assertRaises(VidkitError) as c:
                WaveEnvelopeAnalyst().envelope(p)
            self.assertIn("WAV", c.exception.fix)

    def test_vk139_motion_scale_and_opacity(self):
        """VK-139: scale grows with loudness; opacity falls to 1 - amount when silent."""
        env = EnvelopeSamples(1.0, (0.0, 1.0))
        self.assertEqual(EnvelopeMotion(env, 0.0, "scale", 0.2).sample(1.0, Span(0, 2))[2], 1.2)
        self.assertAlmostEqual(EnvelopeMotion(env, 0.0, "opacity", 0.4).sample(0.0, Span(0, 2))[3], 0.6)
        self.assertEqual(EnvelopeMotion(env, 0.5, "scale", 0.2).sample(0.0, Span(0, 2))[2], 1.1)

    def test_vk139_react_errors_point_to_the_fix(self):
        """VK-139: unknown key, bad amount and a missing sound each raise an error with pointer and fix."""
        scope = _Scope(None)
        for cfg in ("x", {"zzz": 1}, {"amount": 5}, {"to": "voice"}):
            with self.assertRaises(VidkitError) as c:
                react_motion(cfg, scope, "/scenes/0/layers/1/react")
            self.assertTrue(c.exception.fix and c.exception.pointer)
        self.assertIsInstance(react_motion({"to": "voice"}, _Scope(_Holder(EnvelopeSamples(1.0, (0.0,)))), "/p"), EnvelopeMotion)
