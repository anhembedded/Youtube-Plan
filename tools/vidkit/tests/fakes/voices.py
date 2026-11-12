"""Synthetic voices for tests: sentences that are tones of known level, separated by silence."""
from __future__ import annotations

import math
import struct
import wave
from pathlib import Path

RATE = 44100


def write_voice(path: Path, sentences: list[tuple[float, int]], gap: float = 0.4, lead: float = 0.2, tail: float = 0.3) -> list[tuple[float, float]]:
    """Write a mono 16-bit WAV: `lead` seconds of silence, then each `(seconds, amplitude)` sentence as a 440 Hz tone with `gap` seconds of silence after it (the
    last one `tail`). Returns the `(start, end)` second of every sentence."""
    frames, spans, t = [], [], lead
    frames.append(bytes(2 * round(lead * RATE)))
    for k, (seconds, amp) in enumerate(sentences):
        n = round(seconds * RATE)
        frames.append(b"".join(struct.pack("<h", int(amp * math.sin(2 * math.pi * 440 * i / RATE))) for i in range(n)))
        spans.append((t, t + n / RATE))
        pause = tail if k == len(sentences) - 1 else gap
        frames.append(bytes(2 * round(pause * RATE)))
        t += n / RATE + pause
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(frames))
    return spans


def rms(path: Path, start: float, end: float) -> float:
    """The root-mean-square level (0 to 32767) of a part of a mono 16-bit WAV."""
    with wave.open(str(path), "rb") as w:
        rate = w.getframerate()
        w.setpos(min(w.getnframes(), round(start * rate)))
        data = w.readframes(max(0, round((end - start) * rate)))
    samples = struct.unpack("<%dh" % (len(data) // 2), data)
    return math.sqrt(sum(v * v for v in samples) / len(samples)) if samples else 0.0


def seconds_of(path: Path) -> float:
    with wave.open(str(path), "rb") as w:
        return w.getnframes() / w.getframerate()
