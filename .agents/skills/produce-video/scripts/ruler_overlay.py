#!/usr/bin/env python3
"""Make a 1920 x 1080 plate (or a transparent overlay) with a measuring ruler for a whole scroll that fills the frame width: a gold line with end caps, a tick for each unit, small numbers and a large label.

Usage: ruler_overlay.py OUT.png LENGTH LABEL [Y] [--strip PICTURE --strip-y CENTRE]
With `--strip` the whole picture of the scroll is drawn first, as wide as the frame, centred at CENTRE (pixels) on the dark backdrop (10, 10, 10), so the plate
equals the last frame of a camera that has pulled back to the whole scroll; without it the result is a transparent overlay.
LENGTH is the real length in the unit of the ticks (13.9 for 13.9 m); LABEL is the text under the ruler; Y is the height of the line in pixels (default 470).
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
GOLD = (214, 178, 92)
FONTS = Path(__file__).resolve().parents[4] / "Docs" / "Resources" / "Fonts"


def main() -> None:
    out, length, label = Path(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    y = int(sys.argv[4]) if len(sys.argv) > 4 else 470
    big = ImageFont.truetype(str(FONTS / "SourceSerif4-Semibold.ttf"), 84)
    small = ImageFont.truetype(str(FONTS / "BeVietnamPro-Regular.ttf"), 26)
    strip = sys.argv[sys.argv.index("--strip") + 1] if "--strip" in sys.argv else None
    lay = Image.new("RGBA", (W, H), (10, 10, 10, 255) if strip else (0, 0, 0, 0))
    if strip:
        pic = Image.open(strip).convert("RGB")
        sh = round(pic.height * W / pic.width)
        cy = int(sys.argv[sys.argv.index("--strip-y") + 1])
        lay.paste(pic.resize((W, sh), Image.LANCZOS), (0, cy - sh // 2))
    d = ImageDraw.Draw(lay)
    m = 4
    d.line((m, y, W - m, y), fill=GOLD + (255,), width=3)
    for x in (m, W - m):
        d.line((x, y - 26, x, y + 26), fill=GOLD + (255,), width=4)
    per = (W - 2 * m) / length
    for i in range(1, int(length) + 1):
        x = m + i * per
        major = i % 2 == 0
        d.line((x, y - (18 if major else 11), x, y + (18 if major else 11)), fill=GOLD + (230,), width=2)
        if major:
            d.text((x, y + 40), str(i), font=small, fill=GOLD + (200,), anchor="mm")
    d.text((m + 12, y + 40), "0", font=small, fill=GOLD + (200,), anchor="mm")
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).text((W // 2, y + 128), label, font=big, fill=(0, 0, 0, 200), anchor="mm")
    shadow = shadow.filter(ImageFilter.GaussianBlur(7))
    lay = Image.alpha_composite(shadow, lay)
    ImageDraw.Draw(lay).text((W // 2, y + 128), label, font=big, fill=GOLD + (255,), anchor="mm")
    lay.save(out)
    print(out)


if __name__ == "__main__":
    main()
