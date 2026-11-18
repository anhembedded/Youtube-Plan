#!/usr/bin/env python3
"""Make a 2 x 2 grid plate of four crops of the museum pictures (to show the range of colour of one object), 1920 x 1080, on the warm backdrop of the silk-tone plates.

Usage: colour_grid.py OUT.jpg  image1.jpg x0,y0,x1,y1  image2.jpg x0,y0,x1,y1  image3.jpg ...  (four images, each with a crop box of the aspect ratio 1.8)
"""
import sys
from pathlib import Path

from PIL import Image

Image.MAX_IMAGE_PIXELS = None
W, H, M, G = 1920, 1080, 50, 20
TOP, MID, BOT = (40, 34, 27), (88, 76, 58), (118, 104, 80)


def backdrop() -> Image.Image:
    im = Image.new("RGB", (W, H))
    px = im.load()
    for y in range(H):
        t = y / H
        a, b, u = (TOP, MID, t / 0.35) if t < 0.35 else (MID, BOT, (t - 0.35) / 0.65)
        c = tuple(round(a[i] + (b[i] - a[i]) * u) for i in range(3))
        for x in range(W):
            px[x, y] = c
    return im


def main() -> None:
    out, rest = Path(sys.argv[1]), sys.argv[2:]
    if len(rest) != 8:
        sys.exit("give four pairs: image and x0,y0,x1,y1")
    pw, ph = (W - 2 * M - G) // 2, (H - 2 * M - G) // 2
    im = backdrop()
    for k in range(4):
        pic = Image.open(rest[2 * k]).convert("RGB").crop(tuple(int(v) for v in rest[2 * k + 1].split(",")))
        im.paste(pic.resize((pw, ph), Image.LANCZOS), (M + (k % 2) * (pw + G), M + (k // 2) * (ph + G)))
    im.save(out, quality=92)
    print(out)


if __name__ == "__main__":
    main()
