#!/usr/bin/env python3
"""Blank/paper-only frame QC: sample video at 2fps, flag frames that are
>97% cream-paper coloured (no art/text). Owner rule: count must be 0
outside intentional fades < 0.3s (this UI has none by construction)."""
import subprocess, sys
import numpy as np

def scan(path):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-vf", "fps=2,scale=160:90",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    fs = 160 * 90 * 3
    n = len(raw) // fs
    blanks = []
    for i in range(n):
        fr = np.frombuffer(raw[i*fs:(i+1)*fs], dtype=np.uint8).reshape(90, 160, 3).astype(int)
        r, g, b = fr[..., 0], fr[..., 1], fr[..., 2]
        paper = (r > 205) & (g > 190) & (b > 155) & ((r - b) < 75) & ((r - b) > 8)
        frac = paper.mean()
        if frac > 0.97:
            blanks.append((round(i / 2, 2), round(float(frac), 4)))
    print(f"{path}: sampled {n} frames @2fps, blank/paper-only {len(blanks)}")
    for t, frac in blanks:
        print(f"  BLANK t={t}s paper_frac={frac}")
    return blanks

if __name__ == "__main__":
    total = sum(len(scan(p)) for p in sys.argv[1:])
    print("TOTAL BLANK", total)
    sys.exit(1 if total else 0)
