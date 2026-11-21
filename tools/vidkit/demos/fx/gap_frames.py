"""One demo frame for each effect gap closed by VK-81 (FX-26, FX-27, FX-28 and the new keys of FX-05, FX-07, FX-15, FX-24, FX-25).

Run from `tools/vidkit`: `python demos/fx/gap_frames.py`. Frames are 1280 x 720 with the real font and the default theme, drawn on synthetic grounds (no archive picture, no
footage): they show the shape of each effect, not a finished shot. Output: `demos/fx/gap_frames/*.png`.
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from vidkit.assets import FileFontSource  # noqa: E402
from vidkit.core import Ctx, PillowCanvas, PillowCanvasFactory, PillowTextRenderer, Theme  # noqa: E402
from vidkit.fx import (ArtilleryFlash, CellGrid, DocumentHighlight, HighlightMark, InfoCard, Loupe, NightGrade, SonarRings, Timeline)  # noqa: E402
from vidkit.project import ConsoleReporter  # noqa: E402

OUT = Path(__file__).parent / "gap_frames"
SIZE = (1280, 720)
SPAN = (0.0, 12.0)
THEME = Theme()
CTX = Ctx(THEME, FileFontSource("BeVietnamPro"), ConsoleReporter(), PillowTextRenderer(), PillowCanvasFactory())


def ground(kind: str) -> PillowCanvas:
    """A synthetic ground: `day` (sky, sea and a grey ship), `black`, `dark` (a deep blue card) or `radar` (green sweep disc)."""
    w, h = SIZE
    im = Image.new("RGB", SIZE, (0, 0, 0))
    d = ImageDraw.Draw(im)
    if kind == "day":
        d.rectangle((0, 0, w, h * 0.55), fill=(150, 190, 235))
        d.rectangle((0, h * 0.55, w, h), fill=(40, 110, 160))
        d.polygon([(w * 0.25, h * 0.55), (w * 0.75, h * 0.55), (w * 0.7, h * 0.66), (w * 0.3, h * 0.66)], fill=(110, 112, 118))
        d.rectangle((w * 0.45, h * 0.44, w * 0.55, h * 0.55), fill=(130, 132, 138))
    elif kind == "dark":
        d.rectangle((0, 0, w, h), fill=(8, 22, 38))
    elif kind == "radar":
        d.rectangle((0, 0, w, h), fill=(4, 12, 8))
        for r in (120, 240, 340):
            d.ellipse((w / 2 - r, h / 2 - r, w / 2 + r, h / 2 + r), outline=(30, 90, 55), width=2)
        d.line((w / 2, h / 2, w * 0.72, h * 0.22), fill=(90, 220, 140), width=4)
    canvas = PillowCanvas(SIZE, (0, 0, 0))
    canvas.paste(im.convert("RGBA"), (0, 0))
    return canvas


def save(name: str, canvas: PillowCanvas) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    canvas.image.convert("RGB").save(OUT / f"{name}.png")
    print("wrote", OUT / f"{name}.png")


def build() -> None:
    c = ground("day")
    NightGrade(SPAN).draw(c, 6.0, CTX)
    InfoCard(["AUGUST 4, 1964 · NIGHT"], SPAN, y=0.14, size=44).draw(c, 6.0, CTX)
    save("FX-26_night-grade", c)

    c = ground("black")
    InfoCard(["4"], SPAN, y=0.5, size=330, opacity=0.35, panel=False).draw(c, 6.0, CTX)
    save("FX-07_card-no-panel", c)

    c = ground("dark")
    SonarRings(SPAN, center=(0.5, 0.52), rings=3, period=3.0, max_radius=0.42).draw(c, 5.0, CTX)
    InfoCard(["SONAR: “TORPEDOES”"], SPAN, y=0.5, size=60).draw(c, 5.0, CTX)
    save("FX-27_sonar-rings", c)

    c = ground("black")
    ArtilleryFlash([2.0, 6.0], SPAN, peak=0.9, decay=0.9, horizon=0.58, spots=[0.2, 0.38, 0.55, 0.72, 0.86], salvo=3, size=0.06).draw(c, 6.05, CTX)
    save("FX-25_horizon-flashes", c)

    c = ground("black")
    InfoCard(["ENTIRE ACTION LEAVES MANY DOUBTS", "EXCEPT FOR APPARENT ATTEMPTED AMBUSH"], SPAN, y=0.4, size=40).draw(c, 6.0, CTX)
    Loupe(None, None, None, (0.3, 0.29, 0.43, 0.36), SPAN, size=0.3, anchor=(0.74, 0.72), to_box=(0.5, 0.29, 0.66, 0.36)).draw(c, 6.0, CTX)
    save("FX-05_loupe-on-card", c)

    c = ground("radar")
    DocumentHighlight(None, [HighlightMark((0.62, 0.2, 0.72, 0.32), start=1.0, kind="ring", grow=0.4)], SPAN).draw(c, 4.0, CTX)
    save("FX-24_ring-on-clip", c)

    c = ground("dark")
    entries = [("Aug 4 night", "ships fire into the dark"), ("Aug 4", "Herrick's cable of doubts"), ("Aug 5 midday", "Operation Pierce Arrow")]
    Timeline(entries, SPAN, cursor=(2.0, 10.0), x=0.2, top=0.22, bottom=0.78).draw(c, 6.0, CTX)
    save("FX-15_timeline-cursor", c)

    c = ground("dark")
    CellGrid(SPAN, total=59, lit=6, first=1.0, step=0.8, box=(0.15, 0.12, 0.85, 0.7)).draw(c, 9.0, CTX)
    InfoCard(["of 59 related reports, the official chronology used 6"], SPAN, y=0.85, size=30).draw(c, 9.0, CTX)
    save("FX-28_cell-grid", c)


if __name__ == "__main__":
    build()
