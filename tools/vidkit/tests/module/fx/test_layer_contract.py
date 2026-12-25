from pathlib import Path
import unittest

from PIL import Image

from tests.contracts import check_samples
from tests.fakes.doubles import FakeCamera, FakeMapSource, flat_footage, make_ctx, make_picture
from vidkit.core import PillowCanvas
from vidkit.core import CameraBox, CameraKey, FocusCropPlanner, PaddedLanczosSampler, PlannedCameraFactory
from vidkit.fx import (CinematicFullbleed, CinematicTypography, DepthLayer, WarpLayer, BendField, ParticleField, ParticlePreset, EffectLayer, Glow, Vignette, AnchoredShapeLayer, AnimatedTextLayer, ArtilleryFlash, CellGrid, NightGrade, ParallaxLayer, SonarRings, Dateline, DocumentHighlight, EditorialTitle, EndCard, MiniMap, ObjectCaption, DetailGrid, FootageLayer, GridCell, HighlightMark, ImageLayer, InfoCard, Loupe, MapJourney, MapPlate, PanTiltReveal, QuestionCard, RulerTimeline, ScaleBracket, SourceLineLayer, SourceTag, SplitCompare, Spotlight, SubtitleLayer,
                       TextLayer, Timeline, TwoLayerCard, Track, TrackAnimation)
from vidkit.comic import (
    ColorShiftLayer,
    ComicSfxTextLayer,
    DeadpanHoldLayer,
    DiagonalSplitLayer,
    ExtractedBubbleOverlayLayer,
    ImpactFrameLayer,
    InsetPanelLayer,
    ManpuAnchorSpec,
    ManpuOverlayLayer,
    MasterFrameMotionLayer,
    PanelBreakingLayer,
    PanelSpec,
    PolygonPanelLayout,
    PolygonPoint,
    SfxTextSpec,
    SpeechBubbleSpec,
    SpeedLinesLayer,
    RadialFocusLinesLayer,
    VerticalGloomLinesLayer,
    DirectionalSpeedLinesLayer,
    ImpactBurstLayer,
    VectorSpeechBubbleLayer,
)
from vidkit.core import PillowBlender, PillowFrameBlender, SmoothStep, Span, TextStyle
from vidkit.render import MemoryLayerProfiler, MonotonicStopwatch, TimedLayer
from vidkit.scene import AnimatedLayer, Crossfade, DissolveLayer, FnLayer, GroupLayer, KeyframeLayerMotion, Layer, MaskedLayer, NullLayer, AdjustSpec, AdjustmentLayer, named_motion_keys

SPAN = (0.0, 3.0)
PIC = make_picture()
CAMERA = PlannedCameraFactory(FocusCropPlanner(0.5, 480), SmoothStep()).build([CameraKey(0.0, CameraBox(200, 150, 300)), CameraKey(3.0, CameraBox(220, 140, 220))],
                                                                         PIC.image.size, (270, 480))
BOX = (120, 120, 280, 180)
_COMIC_POLY = (PolygonPoint(0.1, 0.1), PolygonPoint(0.9, 0.1), PolygonPoint(0.9, 0.9), PolygonPoint(0.1, 0.9))
_COMIC_SPEC = PanelSpec(kind="inset", polygon=_COMIC_POLY)

SAMPLES = {CinematicFullbleed: lambda: CinematicFullbleed(PIC, SPAN, "synthetic", PaddedLanczosSampler()),
           CinematicTypography: lambda: CinematicTypography(SPAN, "Sample"),
           ImageLayer: lambda: ImageLayer(make_picture(), SPAN, "The Met"), TextLayer: lambda: TextLayer("Hello", SPAN),
           SourceLineLayer: lambda: SourceLineLayer("The Met", SPAN),
           DissolveLayer: lambda: DissolveLayer(TextLayer("A", SPAN), TextLayer("B", SPAN), 0.5, 1.0, Crossfade(PillowFrameBlender()), SmoothStep()),
           PanTiltReveal: lambda: PanTiltReveal(PIC, CAMERA, PaddedLanczosSampler(), "The Met", SPAN),
           Spotlight: lambda: Spotlight(CAMERA, BOX, SPAN), ScaleBracket: lambda: ScaleBracket(CAMERA, BOX, "26.8 cm", SPAN),
           Loupe: lambda: Loupe(PIC, CAMERA, PaddedLanczosSampler(), BOX, SPAN),
           SplitCompare: lambda: SplitCompare(PIC, PIC, BOX, BOX, PaddedLanczosSampler(), "The Met | The Met", SPAN),
           InfoCard: lambda: InfoCard(["Thanh Hoa, 2,000 BCE"], SPAN), QuestionCard: lambda: QuestionCard(["Why was it buried?"], SPAN),
           TwoLayerCard: lambda: TwoLayerCard(["Short sword", "The Met"], SPAN), MapJourney: lambda: MapJourney(CAMERA, [(100, 100), (300, 200)], SPAN),
           DetailGrid: lambda: DetailGrid(PIC, BOX, PIC, [GridCell(BOX, "A", 0.5), GridCell(BOX, "B", 1.0)], PaddedLanczosSampler(), "The Met | The Met", SPAN),
           FootageLayer: lambda: FootageLayer(flat_footage([(120, 90, 60)] * 40), PaddedLanczosSampler(), "NARA", SPAN, grain=0.1, vignette=0.3, fade=(0.5, 0.5)),
           TrackAnimation: lambda: TrackAnimation(CAMERA, [Track(((100, 100), (300, 200)), 0.0, 2.0), Track(((120, 100), (320, 220)), 0.5, 2.5, "shot")], SPAN),
           SourceTag: lambda: SourceTag("record", "NARA Record Group 472", SPAN, "HOA KỲ"),
           Dateline: lambda: Dateline("VỊNH BẮC BỘ · ĐÊM 2 THÁNG 8, 1964", SPAN),
           EndCard: lambda: EndCard("Nam tuần đồ", SPAN, fields=[("Tác giả", "Vương Huy")], follow="Follow"),
           MiniMap: lambda: MiniMap(FakeCamera(left=100, speed=10, width=100), make_picture(800, 60), SPAN, labels=("A", "B")),
           ObjectCaption: lambda: ObjectCaption("Nam tuần đồ", SPAN, lines=["Bảo tàng Metropolitan, New York"]),
           Timeline: lambda: Timeline([("ca. 5th c. BCE", "this sword"), ("19th century", "later swords")], SPAN, figure=("2,000+", "YEARS")),
           RulerTimeline: lambda: RulerTimeline(SPAN, 1680, 1780, title="Timeline", events=[{"year": 1698, "label": "1698", "note": "Met"}]),
           MapPlate: lambda: MapPlate(SPAN, (105.0, 125.0, 25.0, 40.0), map_source=FakeMapSource()),
           SubtitleLayer: lambda: SubtitleLayer([(0.0, 3.0, "Look at the handle, not the blade.")], SPAN),
           DocumentHighlight: lambda: DocumentHighlight(CAMERA, [HighlightMark(BOX, start=0.2, kind="underline")], SPAN),
           ArtilleryFlash: lambda: ArtilleryFlash([0.9], SPAN),
           NightGrade: lambda: NightGrade(SPAN), SonarRings: lambda: SonarRings(SPAN), CellGrid: lambda: CellGrid(SPAN, total=59, lit=6),
           EditorialTitle: lambda: EditorialTitle("The Strategic Hamlet Program", SPAN, eyebrow="EPISODE 01 · 1962–1963", subtitle="Defense · Local Government · Services"),
           TimedLayer: lambda: TimedLayer(TextLayer("Timed", SPAN), MonotonicStopwatch(), MemoryLayerProfiler()),
           AnimatedLayer: lambda: AnimatedLayer(TextLayer("Anim", SPAN), KeyframeLayerMotion(named_motion_keys(enter="rise", span=Span(*SPAN)))),
           MaskedLayer: lambda: MaskedLayer(TextLayer("Mask", SPAN), PillowBlender(), mode="normal", mask_box=(10, 10, 100, 100)),
           AnimatedTextLayer: lambda: AnimatedTextLayer("Hello world", Span(*SPAN), (20, 20), TextStyle((255, 255, 255))),
           AnchoredShapeLayer: lambda: AnchoredShapeLayer(CAMERA, BOX, Span(*SPAN), shape="circle", label="Target"),
           ParallaxLayer: lambda: ParallaxLayer(((PIC, 0.2), (PIC, 1.0)), Span(*SPAN), "The Met"),
           NullLayer: lambda: NullLayer(Span(*SPAN)),
           GroupLayer: lambda: GroupLayer(Span(*SPAN), [TextLayer("In group", SPAN), AdjustmentLayer(Span(*SPAN), AdjustSpec(brightness=0.9))]),
           ParticleField: lambda: ParticleField(Span(*SPAN), ParticlePreset("p", 3.0, 0.0, 0.1, 0.0, (255, 255, 255), 0.5, "dot", 0.0, 20), 20, 1),
           DepthLayer: lambda: DepthLayer(EffectLayer(Span(*SPAN), []), 4.0, 10.0),
           WarpLayer: lambda: WarpLayer(Span(*SPAN), BendField(0.05), 4),
           EffectLayer: lambda: EffectLayer(Span(*SPAN), [Vignette(0.4), Glow(8.0, 0.4, 170)]),
           AdjustmentLayer: lambda: AdjustmentLayer(Span(*SPAN), AdjustSpec(brightness=0.8, blur=1.0)),
           PolygonPanelLayout: lambda: PolygonPanelLayout(PIC, _COMIC_SPEC, Span(*SPAN), source="MasterFrame"),
           DiagonalSplitLayer: lambda: DiagonalSplitLayer(PIC, PIC, 0.6, 0.4, Span(*SPAN), source="MasterFrame"),
           InsetPanelLayer: lambda: InsetPanelLayer(PIC, _COMIC_SPEC, Span(*SPAN), source="MasterFrame"),
           PanelBreakingLayer: lambda: PanelBreakingLayer(PolygonPanelLayout(PIC, _COMIC_SPEC, Span(*SPAN), source="MasterFrame"), PIC, Span(*SPAN), source="MasterFrame"),
           MasterFrameMotionLayer: lambda: MasterFrameMotionLayer(PIC, Span(*SPAN), motion_kind="breath", source="MasterFrame"),
           VectorSpeechBubbleLayer: lambda: VectorSpeechBubbleLayer(SpeechBubbleSpec("normal", "Hi!", (0.1, 0.1, 0.5, 0.3)), Span(*SPAN)),
           ExtractedBubbleOverlayLayer: lambda: ExtractedBubbleOverlayLayer(PIC, SpeechBubbleSpec("extracted_overlay", "Hi!", (0.5, 0.1, 0.9, 0.4), overlay_image_path=Path("b.png")), Span(*SPAN)),
           ComicSfxTextLayer: lambda: ComicSfxTextLayer(SfxTextSpec("SPLASH!", (0.5, 0.3)), Span(*SPAN)),
           ManpuOverlayLayer: lambda: ManpuOverlayLayer(ManpuAnchorSpec("sweat"), Span(*SPAN)),
           SpeedLinesLayer: lambda: SpeedLinesLayer(Span(*SPAN)),
           RadialFocusLinesLayer: lambda: RadialFocusLinesLayer(Span(*SPAN)),
           VerticalGloomLinesLayer: lambda: VerticalGloomLinesLayer(Span(*SPAN)),
           DirectionalSpeedLinesLayer: lambda: DirectionalSpeedLinesLayer(Span(*SPAN)),
           ImpactBurstLayer: lambda: ImpactBurstLayer(Span(*SPAN)),
           ImpactFrameLayer: lambda: ImpactFrameLayer(Span(*SPAN)),
           ColorShiftLayer: lambda: ColorShiftLayer(Span(*SPAN)),
           DeadpanHoldLayer: lambda: DeadpanHoldLayer(Span(*SPAN)),
           FnLayer: lambda: FnLayer(lambda t: Image.new("RGB", (270, 480), (30, 40, 50)), SPAN)}


class TestEveryLayer(unittest.TestCase):
    def test_every_layer_satisfies_the_contract(self):
        """VK-47, VK-16, VK-01: each registered layer has a known kind and a real span, an image layer names its source, and drawing at t
        keeps the canvas opaque and gives the same bytes when repeated on a fresh canvas."""
        ctx = make_ctx()
        for cls, layer in check_samples(self, Layer, SAMPLES):
            with self.subTest(cls.__name__):
                from vidkit.core import Span
                from vidkit.scene import LayerKind
                self.assertIsInstance(layer.kind, LayerKind)
                self.assertIsInstance(layer.span, Span)
                self.assertEqual(layer.known, layer.kind != LayerKind.LEGACY)
                self.assertLess(layer.span.start, layer.span.end)
                if layer.kind == LayerKind.IMAGE:
                    self.assertTrue(layer.source)
                shots = []
                for _ in range(2):
                    canvas = PillowCanvas((270, 480), (10, 20, 30))
                    layer.draw(canvas, 1.0, ctx)
                    shots.append(canvas.image.tobytes())
                    self.assertTrue(all(canvas.image.getpixel((x, y))[3] == 255 for x in range(0, 270, 9) for y in range(0, 480, 9)))
                self.assertEqual(shots[0], shots[1])

    def test_every_layer_static_spans_and_clear_cache(self):
        """CR-5, EPIC-016H: every declared static_span produces pixel-identical frames at two distinct timestamps, and clear_cache preserves output."""
        from vidkit.core import Span
        ctx = make_ctx()
        for cls, layer in check_samples(self, Layer, SAMPLES):
            with self.subTest(cls.__name__):
                self.assertIsInstance(layer.static_spans, tuple)
                for s in layer.static_spans:
                    self.assertIsInstance(s, Span)
                    self.assertGreaterEqual(s.start, layer.span.start - 1e-9)
                    self.assertLessEqual(s.end, layer.span.end + 1e-9)
                    t1 = s.start + 0.25 * s.duration
                    t2 = s.start + 0.75 * s.duration
                    c1, c2 = PillowCanvas((270, 480), (10, 20, 30)), PillowCanvas((270, 480), (10, 20, 30))
                    layer.draw(c1, t1, ctx)
                    layer.draw(c2, t2, ctx)
                    self.assertEqual(c1.image.tobytes(), c2.image.tobytes())
                    layer.clear_cache()
                    c3 = PillowCanvas((270, 480), (10, 20, 30))
                    layer.draw(c3, t1, ctx)
                    self.assertEqual(c1.image.tobytes(), c3.image.tobytes())

    def test_transparent_footage_layer_satisfies_determinism_and_opaque_canvas(self):
        """VK-91, VK-47: FootageLayer(..., transparent=True) preserves opaque destination canvas, determinism, and clear_cache."""
        ctx = make_ctx()
        layer = FootageLayer(flat_footage([(120, 90, 60)] * 40), PaddedLanczosSampler(), "", SPAN, transparent=True)
        self.assertEqual(layer.kind, "overlay")
        c1, c2 = PillowCanvas((270, 480), (10, 20, 30)), PillowCanvas((270, 480), (10, 20, 30))
        layer.draw(c1, 1.0, ctx)
        layer.clear_cache()
        layer.draw(c2, 1.0, ctx)
        self.assertEqual(c1.image.tobytes(), c2.image.tobytes())
        self.assertTrue(all(c1.image.getpixel((x, y))[3] == 255 for x in range(0, 270, 9) for y in range(0, 480, 9)))
