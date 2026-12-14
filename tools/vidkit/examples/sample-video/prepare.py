#!/usr/bin/env python3
"""Make the inputs of the sample video that are not kept in Git: two pictures and a stand-in voice (one tone file per spoken line).

The pictures are drawn here. The voice is one tone file per spoken line, as long as the line would take to read: it has no words. The timeline (`timeline.json`) places the lines
and sets the pauses. In a real video each line is an AI or a human voice that reads the script.

Usage (from `tools/vidkit`):  python3 examples/sample-video/prepare.py
Needs Pillow and ffmpeg. Writes `images/` and `voice/` next to the script; both are ignored by Git.
"""
from __future__ import annotations

import math
import struct
import sys
import wave
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
try:
    import vidkit  # noqa: F401  (already on the path, for example with PYTHONPATH)
except ImportError:
    sys.path.insert(0, str(HERE.parents[1]))                  # tools/vidkit: the kit itself

VIDEO = HERE / "Docs" / "Niches" / "DEMO_Sample" / "Videos" / "hello-object-2026"
RATE, CHARS_PER_SECOND = 44100, 14.0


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


LINES = ("Look at the rim of this bronze disc.", "Its pattern repeats exactly eight times.", "Beside a clay vase from the same workshop, the disc looks small.",
         "Yet both carry the same border.", "Objects like these were made over three generations.", "Which one would you keep?")


def voice(out: Path) -> int:
    """One tone file per spoken line (`VA-03_L1.wav`, `VA-04_L2.wav`, ...), as long as the line takes to read; returns the number of lines. The timeline places them (D-212)."""
    out.mkdir(exist_ok=True)
    for k, sentence in enumerate(LINES, 1):
        n = round(max(0.8, len(sentence) / CHARS_PER_SECOND) * RATE)
        with wave.open(str(out / f"VA-{k + 2:02d}_L{k}.wav"), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(RATE)
            w.writeframes(b"".join(struct.pack("<h", int(9000 * math.sin(2 * math.pi * (220 + 55 * k) * i / RATE))) for i in range(n)))
    return len(LINES)


def main() -> int:
    images, clips = VIDEO / "images", VIDEO / "voice"
    images.mkdir(exist_ok=True)
    disc(images / "VA-01_disc.png")
    vase(images / "VA-02_vase.png")
    n = voice(clips)
    print(f"wrote 2 pictures in {images} and {n} spoken lines in {clips}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
