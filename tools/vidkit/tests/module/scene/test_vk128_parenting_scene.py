"""Module test: a follower drawn in a real `LayeredScene` moves with a null parent (VK-128)."""
import unittest

from vidkit.core import Composition, Ctx, PillowCanvasFactory, PillowTextRenderer, Span, Theme
from vidkit.scene import AnimatedLayer, KeyframeLayerMotion, Layer, LayerKind, LayeredScene, NullLayer, ParentLink, StandardParentRegistry


class _Dot(Layer):
    @property
    def kind(self) -> LayerKind: return LayerKind.OVERLAY
    @property
    def span(self) -> Span: return Span(0.0, 2.0)
    @property
    def source(self) -> str: return ""
    @property
    def text(self) -> str: return ""
    def draw(self, canvas, t, ctx) -> None:
        canvas.fill((255, 0, 0))


class TestVk128ParentingScene(unittest.TestCase):
    def test_vk128_follower_is_drawn_where_its_null_parent_has_moved(self):
        """VK-128: the follower's drawn pixels shift by the null parent's displacement."""
        span = Span(0.0, 2.0)
        move = KeyframeLayerMotion(((0.0, 0.0, 0.0, 1.0, 1.0, 0.0), (1.0, 0.0, 10.0, 1.0, 1.0, 0.0)))
        reg = StandardParentRegistry()
        reg.declare("rig", move, span, "/0")
        follower = AnimatedLayer(_Dot(), reg.follow(ParentLink("dot", "rig"), None, "/1"), "rig")
        scene = LayeredScene("SC-1", Composition(32, 32, 10, 2.0), (AnimatedLayer(NullLayer(span), move), follower))
        ctx = Ctx(Theme(), None, None, PillowTextRenderer(), canvas_factory=PillowCanvasFactory())
        top = scene.frame(1.0, ctx)
        self.assertEqual(top.getpixel((16, 16))[:3], (255, 0, 0))
        self.assertEqual(scene.layers[1].transform_at(1.0)[1], 10.0)
        self.assertEqual(scene.layers[1].follows, "rig")


if __name__ == "__main__":
    unittest.main()
