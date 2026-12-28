#!/usr/bin/env python3
"""Render one PDF page, or a crop of it, to an image (for a document picture in a video).

Usage: python3 pdf_crop.py <file.pdf> <page, 1-based PDF page> <out.jpg> [--box x0 y0 x1 y1] [--scale 4] [--rgb]
  --box   crop as fractions of the page (0 to 1), e.g. --box 0.418 0.105 0.812 0.547
  --scale render scale (1 = 72 dpi); 4 is enough for a 1080p frame
Needs pypdfium2 and Pillow: python3 -m pip install --user pypdfium2 (owner approved 2026-11-19; Apache or BSD licence).
The page is not modified: only cropped and saved. Note the book page number differs from the PDF page number.
Look at the output before using it; record it in the video's Image-Rights-List.md.
"""
import argparse
import sys

try:
    import pypdfium2 as pdfium
except ImportError:
    sys.exit("pypdfium2 is not installed: python3 -m pip install --user pypdfium2")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("page", type=int)
    ap.add_argument("out")
    ap.add_argument("--box", type=float, nargs=4, metavar=("X0", "Y0", "X1", "Y1"))
    ap.add_argument("--scale", type=float, default=4.0)
    ap.add_argument("--rgb", action="store_true", help="keep colour (default: grey, smaller)")
    a = ap.parse_args()
    pdf = pdfium.PdfDocument(a.pdf)
    if not 1 <= a.page <= len(pdf):
        sys.exit("page %d is outside 1..%d" % (a.page, len(pdf)))
    img = pdf[a.page - 1].render(scale=a.scale).to_pil()
    img = img.convert("RGB" if a.rgb else "L")
    if a.box:
        w, h = img.size
        x0, y0, x1, y1 = a.box
        img = img.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
    img.convert("RGB").save(a.out, quality=90)
    print("wrote %s %dx%d" % (a.out, img.size[0], img.size[1]))


if __name__ == "__main__":
    main()
