#!/usr/bin/env python3
"""Make the inputs of the sample video that are not kept in Git: two pictures and a stand-in voice.

The pictures are drawn here. The voice is a row of tones, one per sentence of the script, as long as the sentence would take to read: it has no words, but it has the
pauses the kit needs to time the scenes. In a real video the voice is an AI or a human voice that reads `script.md`.

Usage (from `tools/vidkit`):  python3 examples/sample-video/prepare.py
Needs Pillow and ffmpeg. Writes `images/` and `clips/` next to the script; both are ignored by Git.
"""
from __future__ import annotations

import math
import struct
import subprocess
import sys
import wave
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
try:
    import vidkit  # noqa: F401  (already on the path, for example with PYTHONPATH)
except ImportError:
    sys.path.insert(0, str(HERE.parents[1]))                  # tools/vidkit: the kit itself

from vidkit.audio import AbbreviationSentenceSplitter, MarkdownScriptVoiceReader   # noqa: E402

VIDEO = HERE / "Docs" / "Niches" / "DEMO_Sample" / "Videos" / "hello-object-2026"
RATE, CHARS_PER_SECOND, GAP, LEAD, TAIL = 44100, 14.0, 0.5, 0.2, 0.5


def disc(path: Path) -> None:
    """A bronze disc with a rim of eight notches on a dark ground (1600 x 1200)."""
    img = Image.new("RGB", (1600, 1200), (38, 40, 44))
    draw = ImageDraw.Draw(img)
    cx, cy = 800, 600
    for r, shade in ((470, (140, 96, 52)), (440, (176, 122, 66)), (330, (150, 104, 58)), (120, (190, 136, 76))):
        draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=shade)
    for k in range(8):
        a = math.radians(k * 45)
        x, y = cx + 385 * math.cos(a), cy + 385 * math.sin(a)
        draw.ellipse((x - 26, y - 26, x + 26, y + 26), fill=(96, 66, 36))
    img.save(path)


def vase(path: Path) -> None:
    """A clay vase with the same border of eight notches, drawn on the same ground."""
    img = Image.new("RGB", (1600, 1200), (38, 40, 44))
    draw = ImageDraw.Draw(img)
    draw.polygon([(700, 150), (900, 150), (930, 300), (1060, 560), (1000, 980), (600, 980), (540, 560), (670, 300)], fill=(150, 92, 66))
    draw.rectangle((660, 120, 940, 170), fill=(170, 108, 78))
    for k in range(8):
        x = 575 + k * 64
        draw.ellipse((x, 540, x + 40, 580), fill=(108, 64, 44))
    img.save(path)


def voice(script: Path, out: Path) -> int:
    """One tone per sentence, as long as the sentence takes to read, with a pause of half a second after it; returns the number of sentences."""
    sentences = [s for _, text in MarkdownScriptVoiceReader().read(script) for s in AbbreviationSentenceSplitter().split(text)]
    frames = [bytes(2 * round(LEAD * RATE))]
    for k, sentence in enumerate(sentences):
        n = round(max(0.8, len(sentence) / CHARS_PER_SECOND) * RATE)
        frames.append(b"".join(struct.pack("<h", int(9000 * math.sin(2 * math.pi * 220 * i / RATE))) for i in range(n)))
        frames.append(bytes(2 * round((TAIL if k == len(sentences) - 1 else GAP) * RATE)))
    wav = out.with_suffix(".wav")
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(frames))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav.as_posix(), "-ac", "1", out.as_posix()], check=True)
    wav.unlink()
    return len(sentences)


def main() -> int:
    images, clips = VIDEO / "images", VIDEO / "clips"
    images.mkdir(exist_ok=True)
    clips.mkdir(exist_ok=True)
    disc(images / "VA-01_disc.png")
    vase(images / "VA-02_vase.png")
    n = voice(VIDEO / "script.md", clips / "voice.mp3")
    print(f"wrote 2 pictures in {images} and a voice of {n} sentences in {clips}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
