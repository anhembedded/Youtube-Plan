"""Draws one small demo frame for each of the layout keys added for the AMN-13 gulf-of-tonkin-1964 preview gaps (groups A and D, 2026-11-21).

Run from the repository root: `PYTHONPATH=tools/vidkit python tools/vidkit/demos/fx/gaps/make_gap_frames.py`. It reads pictures from the video's `images/` folder, uses the theme and fonts of the AMN-13 niche pack and
writes four 960 x 540 JPEG frames next to this script. The words on the frames are placeholders, not facts about the pictures.
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image

from vidkit.assets import FileFontSource, ImageStore
from vidkit.core import Ctx, PaddedLanczosSampler, PillowCanvas, PillowCanvasFactory, PillowTextRenderer
from vidkit.fx import HighlightMark, ImageLayer, InfoCard, LabelCardPainter, ObjectCaption, SourceLineLayer, SplitCompare
from vidkit.project.impl.json_niche_pack_loader import JsonNichePackLoader
from vidkit.project.impl.console_reporter import ConsoleReporter

REPO = Path(__file__).resolve().parents[5]
NICHE = "AMN-13_Vietnam-War-Vietnamese-Eyes"
IMAGES = REPO / "Docs" / "Niches" / NICHE / "Videos" / "gulf-of-tonkin-1964" / "images"
OUT = Path(__file__).resolve().parent
SIZE, SPAN = (960, 540), (0.0, 8.0)


def centre_box(picture, share: float = 0.5) -> tuple[float, float, float, float]:
    """A box of `share` of the picture's width and height around its centre."""
    w, h = picture.image.size
    return (w * (1 - share) / 2, h * (1 - share) / 2, w * (1 + share) / 2, h * (1 + share) / 2)


def save(name: str, layers, ctx: Ctx, t: float = 4.0) -> None:
    canvas = PillowCanvas(SIZE, ctx.theme.background)
    for layer in layers:
        layer.draw(canvas, t, ctx)
    canvas.image.convert("RGB").save(OUT / name, quality=82)


def main() -> None:
    pack = JsonNichePackLoader(REPO).load(NICHE)
    ctx = Ctx(pack.theme, FileFontSource(pack.font_family, fonts=pack.fonts, niche_dir=pack.niche_dir), ConsoleReporter(), PillowTextRenderer(), PillowCanvasFactory())
    store, sampler = ImageStore(), PaddedLanczosSampler()
    maddox, turner = store.load(IMAGES / "VA-01_NH-97908_Maddox-1964-03-21.jpg"), store.load(IMAGES / "VA-15_Turner-Joy-NH98257.jpg")
    page = store.load(IMAGES / "VA-22_Joint-Resolution-Southeast-Asia.jpg")
    marks = [(0, HighlightMark(centre_box(maddox, 0.3), start=1.0, kind="box", grow=0.0)), (1, HighlightMark(centre_box(turner, 0.3), start=2.0, kind="highlight"))]
    split = SplitCompare(maddox, turner, centre_box(maddox), centre_box(turner), sampler, "NHHC | NHHC", SPAN, margin=1.6, layout="columns", marks=marks, labels=("USS Maddox", "USS Turner Joy"))
    save("columns_split_marks_sources.jpg", [split, SourceLineLayer("USN photo, NHHC", SPAN, 30, 0.93, "left"), SourceLineLayer("USN photo, NHHC", SPAN, 30, 0.93, "right")], ctx)
    ground = ImageLayer(store.load(IMAGES / "VA-09_background-plain.jpg"), SPAN, "demo")
    cards = [InfoCard(["LEFT", "Card in the left column"], SPAN, y=0.45, painter=LabelCardPainter(), column="left"), InfoCard(["RIGHT", "Card in the right column"], SPAN, y=0.45, painter=LabelCardPainter(), column="right")]
    save("cards_left_right.jpg", [ground, *cards, SourceLineLayer("Source of the left card", SPAN, 30, 0.8, "left"), SourceLineLayer("Source of the right card", SPAN, 30, 0.8, "right")], ctx)
    caption = ObjectCaption("USS Maddox", SPAN, ["Destroyer, DD-731", "Gulf of Tonkin, 1964"], at=(0.56, 0.52))
    save("caption_near_object.jpg", [ImageLayer(maddox, SPAN, "demo"), SourceLineLayer("NHHC", SPAN), caption], ctx)
    save("source_line_below_page_text.jpg", [ImageLayer(page, SPAN, "demo"), SourceLineLayer("National Archives", SPAN, 30, 0.94)], ctx)
    Image.open(OUT / "caption_near_object.jpg").close()


if __name__ == "__main__":
    main()
