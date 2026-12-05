from pathlib import Path
import unittest

from PIL import Image

from vidkit.assets import FileCharacterBundleSource
from vidkit.comic import (
    CharacterBundleSource,
    ColorShiftLayer,
    ComicFxEffect,
    ComicSfxTextLayer,
    ComicSpeechRenderer,
    DeadpanHoldLayer,
    DiagonalSplitLayer,
    DirectionalSpeedLinesLayer,
    ExtractedBubbleOverlayLayer,
    ImpactBurstLayer,
    ImpactFrameLayer,
    InsetPanelLayer,
    LayerDecomposer,
    LayerRegion,
    ManpuAnchorSpec,
    ManpuOverlayLayer,
    MasterFrameMotion,
    MasterFrameMotionLayer,
    MasterFrameSpec,
    OpenCvLayerDecomposer,
    PanelBreakingLayer,
    PanelFrameLayout,
    PanelSpec,
    PillowLayerDecomposer,
    PolygonPanelLayout,
    PolygonPoint,
    RadialFocusLinesLayer,
    SfxTextSpec,
    SpeechBubbleSpec,
    SpeedLinesLayer,
    VectorSpeechBubbleLayer,
    VerticalGloomLinesLayer,
)
from vidkit.core import Picture, PillowCanvas, Span
from vidkit.scene import Layer, LayerKind
from tests.contracts import check_samples
from tests.fakes.doubles import make_ctx


def _pic(rgba: tuple[int, int, int, int] = (90, 140, 200, 255)) -> Picture:
    return Picture(Image.new("RGBA", (270, 480), rgba), (10, 20, 30))


_SPAN = Span(0.0, 3.0)
_POLY = (
    PolygonPoint(0.1, 0.1),
    PolygonPoint(0.9, 0.1),
    PolygonPoint(0.9, 0.9),
    PolygonPoint(0.1, 0.9),
)
_SPEC = PanelSpec(kind="inset", polygon=_POLY)


class LayerDecomposerContract:
    """VK-157, D-116: every LayerDecomposer produces deterministic bg plate + per-region RGBA cutouts."""

    def make_decomposer(self) -> LayerDecomposer:
        raise NotImplementedError

    def test_decompose_contract_determinism_and_alpha(self):
        base = _pic()
        region = LayerRegion(name="fg", polygon=_POLY, z_order=1, motion_kind="breath")
        spec = MasterFrameSpec(image_path=Path("m.png"), regions=(region,))
        dec = self.make_decomposer()
        bg1, fg1 = dec.decompose(base, spec, {})
        bg2, fg2 = dec.decompose(base, spec, {})
        self.assertEqual(bg1.image.tobytes(), bg2.image.tobytes())
        self.assertEqual(len(fg1), 1)
        self.assertEqual(fg1[0].image.tobytes(), fg2[0].image.tobytes())
        self.assertEqual(fg1[0].image.getpixel((0, 0))[3], 0)
        self.assertEqual(fg1[0].image.getpixel((135, 240))[3], 255)


class TestPillowDecomposerContract(LayerDecomposerContract, unittest.TestCase):
    def make_decomposer(self) -> LayerDecomposer:
        return PillowLayerDecomposer()


class TestOpenCvDecomposerContract(LayerDecomposerContract, unittest.TestCase):
    def make_decomposer(self) -> LayerDecomposer:
        return OpenCvLayerDecomposer()


class TestComicLayerContracts(unittest.TestCase):
    def test_vk156_vk157_comic_layers_satisfy_layer_contract(self):
        """VK-47, VK-156, VK-157: all panels/layers implementations satisfy Layer contract, bounds(t), & determinism; LayerDecomposer covers all impls."""
        decomposers = {
            PillowLayerDecomposer: lambda: PillowLayerDecomposer(),
            OpenCvLayerDecomposer: lambda: OpenCvLayerDecomposer(),
        }
        for cls, dec in check_samples(self, LayerDecomposer, decomposers):
            with self.subTest(decomposer=cls.__name__):
                self.assertIsInstance(dec, LayerDecomposer)

        bundle_sources = {
            FileCharacterBundleSource: lambda: FileCharacterBundleSource(Path(".")),
        }
        for cls, bsrc in check_samples(self, CharacterBundleSource, bundle_sources):
            with self.subTest(bundle_source=cls.__name__):
                self.assertIsInstance(bsrc, CharacterBundleSource)

        panel_samples = {
            PolygonPanelLayout: lambda: PolygonPanelLayout(_pic(), _SPEC, _SPAN, source="MasterFrame"),
            DiagonalSplitLayer: lambda: DiagonalSplitLayer(_pic(), _pic((200, 90, 40, 255)), 0.6, 0.4, _SPAN, source="MasterFrame"),
            InsetPanelLayer: lambda: InsetPanelLayoutProxy(),
        }
        motion_samples = {
            MasterFrameMotionLayer: lambda: MasterFrameMotionLayer(_pic(), _SPAN, motion_kind="breath", source="MasterFrame"),
        }
        speech_samples = {
            VectorSpeechBubbleLayer: lambda: VectorSpeechBubbleLayer(SpeechBubbleSpec("normal", "Hi!", (0.1, 0.1, 0.5, 0.3)), _SPAN),
            ExtractedBubbleOverlayLayer: lambda: ExtractedBubbleOverlayLayer(_pic(), SpeechBubbleSpec("extracted_overlay", "Hi!", (0.1, 0.1, 0.5, 0.3), overlay_image_path=Path("b.png")), _SPAN),
            ComicSfxTextLayer: lambda: ComicSfxTextLayer(SfxTextSpec("SPLASH!", (0.5, 0.5)), _SPAN),
        }
        fx_samples = {
            ManpuOverlayLayer: lambda: ManpuOverlayLayer(ManpuAnchorSpec("sweat"), _SPAN),
            SpeedLinesLayer: lambda: SpeedLinesLayer(_SPAN),
            RadialFocusLinesLayer: lambda: RadialFocusLinesLayer(_SPAN),
            VerticalGloomLinesLayer: lambda: VerticalGloomLinesLayer(_SPAN),
            DirectionalSpeedLinesLayer: lambda: DirectionalSpeedLinesLayer(_SPAN),
            ImpactBurstLayer: lambda: ImpactBurstLayer(_SPAN),
            ImpactFrameLayer: lambda: ImpactFrameLayer(_SPAN),
            ColorShiftLayer: lambda: ColorShiftLayer(_SPAN),
            DeadpanHoldLayer: lambda: DeadpanHoldLayer(_SPAN),
        }
        ctx = make_ctx()
        checked_layers: list[tuple[type, Layer]] = [
            (PanelBreakingLayer, PanelBreakingLayer(PolygonPanelLayout(_pic(), _SPEC, _SPAN, source="MasterFrame"), _pic((255, 0, 128, 255)), _SPAN, source="MasterFrame")),
        ]
        for abc, grp in ((PanelFrameLayout, panel_samples), (MasterFrameMotion, motion_samples), (ComicSpeechRenderer, speech_samples), (ComicFxEffect, fx_samples)):
            checked_layers.extend(check_samples(self, abc, grp))
        for cls, layer in checked_layers:
            with self.subTest(cls.__name__):
                self.assertIsInstance(layer, Layer)
                self.assertIsInstance(layer.kind, LayerKind)
                self.assertEqual(layer.span, _SPAN)
                if cls is not DeadpanHoldLayer:
                    self.assertIsNotNone(layer.bounds(1.0, ctx, (270, 480)))
                self.assertIsNone(layer.bounds(5.0, ctx, (270, 480)))
                c1, c2 = PillowCanvas((270, 480), (10, 20, 30)), PillowCanvas((270, 480), (10, 20, 30))
                layer.draw(c1, 1.0, ctx)
                layer.draw(c2, 1.0, ctx)
                self.assertEqual(c1.image.tobytes(), c2.image.tobytes())


def InsetPanelLayoutProxy():
    return InsetPanelLayer(_pic((200, 90, 40, 255)), _SPEC, _SPAN, source="MasterFrame")
