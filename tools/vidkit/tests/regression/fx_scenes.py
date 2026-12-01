"""The scene behind each golden frame of an effect (VK-13): small, deterministic, built only from the fakes and the kit's own classes.

Run `python3 -m tests.regression.fx_scenes` from tools/vidkit to rewrite the golden files after a change that is meant to alter an effect; the reason
goes into tests/regression/golden/GOLDEN.md in the same commit (VK-29).
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw

from tests.fakes.doubles import FakeCamera, FakeFootageClip, make_ctx, make_picture
from vidkit.core import (CameraBox, CameraKey, FocusCropPlanner, PaddedLanczosSampler, PillowCanvas, PillowFrameBlender, PlannedCameraFactory, SmoothStep)
from vidkit.fx import (ArtilleryFlash, CellGrid, EditorialTitle, NightGrade, SonarRings, Dateline, DocumentHighlight, EndCard, HighlightMark, ObjectCaption, ImageLayer, InfoCard, Loupe, MapJourney, MicroPush, MiniMap, PanTiltReveal, QuestionCard, ScaleBracket, SoftOpen, SourceTag, SplitCompare, Spotlight,
                       SubtitleLayer, Timeline, TwoLayerCard, Wipe, DetailGrid, FootageLayer, GridCell, Track, TrackAnimation)
from vidkit.scene import Crossfade

GOLDEN = Path(__file__).parent / "golden" / "fx"
SIZE, SPAN = (270, 480), (0.0, 4.0)
PIC, OTHER = make_picture(), make_picture(rect=(250, 60, 380, 200), colour=(200, 40, 40))
CAM = PlannedCameraFactory(FocusCropPlanner(0.5, SIZE[1]), SmoothStep()).build(
    [CameraKey(0.0, CameraBox(200, 150, 300)), CameraKey(4.0, CameraBox(230, 150, 200))], PIC.image.size, SIZE)
BOX = (120, 120, 280, 180)
T = 2.0
SCROLL = make_picture(1400, 70, rect=(300, 10, 420, 60), colour=(60, 90, 160))          # a long low picture for the mini map (FX-23)


def archive_film() -> FakeFootageClip:
    """Twenty frames of a flat grey 3:2 picture with a dark building that moves one step to the right in every frame (VK-63)."""
    frames = []
    for i in range(20):
        im = Image.new("RGB", (144, 96), (150, 150, 146))
        d = ImageDraw.Draw(im)
        d.rectangle((10 + 4 * i, 40, 50 + 4 * i, 96), fill=(40, 40, 44))
        d.rectangle((0, 84, 144, 96), fill=(90, 90, 86))
        frames.append(im)
    return FakeFootageClip(frames, 10.0)


def sampler() -> PaddedLanczosSampler:
    return PaddedLanczosSampler()


def base():
    return PanTiltReveal(PIC, CAM, sampler(), "The Met", SPAN)


def frame_of(*layers, t: float = T) -> Image.Image:
    canvas = PillowCanvas(SIZE, (18, 22, 26))
    ctx = make_ctx()
    for layer in layers:
        layer.draw(canvas, t, ctx)
    return canvas.image.convert("RGB")


def blended(transition, u: float = 0.5) -> Image.Image:
    a, b = frame_of(ImageLayer(PIC, SPAN, "x", MicroPush(0.0))), frame_of(ImageLayer(OTHER, SPAN, "x", MicroPush(0.0)))
    return transition.blend(a.convert("RGBA"), b.convert("RGBA"), u).convert("RGB")


def cases() -> dict[str, tuple]:
    """`FX-nn -> (frame with the effect, the same frame without it)`; both are built on demand so a golden cannot hide a missing effect."""
    plain = ImageLayer(PIC, SPAN, "x", MicroPush(0.0))
    return {
        "FX-01": (frame_of(ImageLayer(PIC, SPAN, "x", MicroPush(0.06))), frame_of(plain)),
        "FX-02": (frame_of(base()), frame_of(plain)),
        "FX-03": (frame_of(base(), Spotlight(CAM, BOX, SPAN)), frame_of(base())),
        "FX-04": (frame_of(base(), ScaleBracket(CAM, BOX, "26.8 cm", SPAN)), frame_of(base())),
        "FX-05": (frame_of(base(), Loupe(PIC, CAM, sampler(), BOX, SPAN)), frame_of(base())),
        "FX-06": (frame_of(SplitCompare(PIC, OTHER, BOX, (250, 60, 380, 200), sampler(), "A | B", SPAN)), frame_of(base())),
        "FX-07": (frame_of(base(), InfoCard(["Thanh Hoa", "2,000 BCE"], SPAN)), frame_of(base())),
        "FX-08": (frame_of(base(), MapJourney(CAM, [(100, 100), (300, 200), (350, 80)], SPAN, draw_seconds=2.0)), frame_of(base())),
        "FX-09": (frame_of(base(), QuestionCard(["Why was it buried?"], SPAN)), frame_of(base())),
        "FX-10": (frame_of(base(), TwoLayerCard(["Short sword", "The Met"], SPAN)), frame_of(base())),
        "FX-11": (blended(Crossfade(PillowFrameBlender())), blended(Crossfade(PillowFrameBlender()), 0.0)),
        "FX-12": (blended(SoftOpen(PillowFrameBlender()), 0.4), blended(SoftOpen(PillowFrameBlender()), 0.0)),
        "FX-13": (blended(Wipe()), blended(Wipe(), 0.0)),
        "FX-17": (frame_of(FootageLayer(archive_film(), sampler(), "NARA", SPAN, grain=0.08, vignette=0.45, seed=3)), frame_of(plain)),
        "FX-18": (frame_of(base(), TrackAnimation(CAM, [Track(((100, 100), (240, 200), (340, 190)), 0.5, 3.0, colour=(30, 90, 170), width=6), Track(((110, 90), (330, 200)), 1.5, 3.0, "shot", colour=(214, 150, 20), width=6)], SPAN)), frame_of(base())),
        "FX-19": (frame_of(base(), SourceTag("record", "NARA Record Group 472", SPAN, "HOA KỲ")), frame_of(base())),
        "FX-20": (frame_of(base(), Dateline("VỊNH BẮC BỘ · ĐÊM 2 THÁNG 8, 1964", SPAN)), frame_of(base())),
        "FX-21": (frame_of(base(), EndCard("Short sword", SPAN, eyebrow="Museum record", fields=[("Date", "5th c. BCE")], museum="The Met", follow="Follow")), frame_of(base())),
        "FX-23": (frame_of(base(), MiniMap(FakeCamera(left=700, speed=-100, width=280), SCROLL, SPAN, labels=("L", "R"))), frame_of(base())),
        "FX-22": (frame_of(base(), ObjectCaption("Short sword", SPAN, lines=["The Met, New York", "No. 1979.5a · Museum photo"])), frame_of(base())),
        "FX-16": (frame_of(DetailGrid(PIC, BOX, OTHER, [GridCell(BOX, "ROBE", 0.5), GridCell((250, 60, 380, 200), "HEAD", 1.0), GridCell((240, 50, 390, 210), "EAR", 1.5),
                                                        GridCell((0, 0, 400, 300), "WHOLE", 5.0, 1.05)], sampler(), "A | B", SPAN)), frame_of(base())),
        "FX-15": (frame_of(base(), Timeline([("ca. 5th-2nd c. BCE", "this sword"), ("19th century", "similar swords")], SPAN, figure=("2,000+", "YEARS"))), frame_of(base())),
        "FX-14": (frame_of(base(), SubtitleLayer([(0.0, 4.0, "This sword is more than two thousand years old.")], SPAN)), frame_of(base())),
        "FX-24": (frame_of(base(), DocumentHighlight(CAM, [HighlightMark(BOX, start=0.4, kind="underline", grow=0.4)], SPAN, dim=0.3)), frame_of(base())),
        "FX-25": (frame_of(base(), ArtilleryFlash([1.9], SPAN, peak=0.7, decay=0.4)), frame_of(base())),
        "FX-26": (frame_of(base(), NightGrade(SPAN)), frame_of(base())),
        "FX-27": (frame_of(base(), SonarRings(SPAN, center=(0.5, 0.5), rings=3, period=2.4, max_radius=0.45)), frame_of(base())),
        "FX-28": (frame_of(base(), CellGrid(SPAN, total=59, lit=6, first=0.3, step=0.25)), frame_of(base())),
        "FX-29": (frame_of(base(), EditorialTitle("The Strategic Hamlet Program", SPAN, eyebrow="Vietnam 1962", subtitle="A map of the plan")), frame_of(base())),
    }


def update() -> None:
    GOLDEN.mkdir(parents=True, exist_ok=True)
    for fx_id, (frame, _) in cases().items():
        frame.save(GOLDEN / f"{fx_id}.png")
        print("wrote", GOLDEN / f"{fx_id}.png")


if __name__ == "__main__":
    update()
