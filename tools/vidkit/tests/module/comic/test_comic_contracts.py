from pathlib import Path
import unittest

from PIL import Image

from vidkit.assets import FileCharacterBundleSource
from vidkit.comic import (
    CharacterBundleSource,
    DiagonalSplitLayer,
    InsetPanelLayer,
    LayerDecomposer,
    LayerRegion,
    MasterFrameMotionLayer,
    MasterFrameSpec,
    OpenCvLayerDecomposer,
    PanelBreakingLayer,
    PanelSpec,
    PillowLayerDecomposer,
    PolygonPanelLayout,
    PolygonPoint,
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

        samples = {
            PolygonPanelLayout: lambda: PolygonPanelLayout(_pic(), _SPEC, _SPAN, source="MasterFrame"),
            DiagonalSplitLayer: lambda: DiagonalSplitLayer(_pic(), _pic((200, 90, 40, 255)), 0.6, 0.4, _SPAN, source="MasterFrame"),
            InsetPanelLayer: lambda: InsetPanelLayoutProxy(),
            PanelBreakingLayer: lambda: PanelBreakingLayer(PolygonPanelLayout(_pic(), _SPEC, _SPAN, source="MasterFrame"), _pic((255, 0, 128, 255)), _SPAN, source="MasterFrame"),
            MasterFrameMotionLayer: lambda: MasterFrameMotionLayer(_pic(), _SPAN, motion_kind="breath", source="MasterFrame"),
        }
        ctx = make_ctx()
        for cls, make_layer in samples.items():
            layer = make_layer()
            with self.subTest(cls.__name__):
                self.assertIsInstance(layer, Layer)
                self.assertIsInstance(layer.kind, LayerKind)
                self.assertEqual(layer.span, _SPAN)
                self.assertIsNotNone(layer.bounds(1.0, ctx, (270, 480)))
                self.assertIsNone(layer.bounds(5.0, ctx, (270, 480)))
                c1, c2 = PillowCanvas((270, 480), (10, 20, 30)), PillowCanvas((270, 480), (10, 20, 30))
                layer.draw(c1, 1.0, ctx)
                layer.draw(c2, 1.0, ctx)
                self.assertEqual(c1.image.tobytes(), c2.image.tobytes())


def InsetPanelLayoutProxy():
    return InsetPanelLayer(_pic((200, 90, 40, 255)), _SPEC, _SPAN, source="MasterFrame")
