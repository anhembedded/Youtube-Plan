"""VK-142 (D-200): a group draws its layers on one clear sheet; filters inside it touch only them, and every filter keeps transparency."""
import unittest

from vidkit.core import PillowCanvasFactory, Span
from vidkit.fx import EffectLayer, WarpLayer
from vidkit.fx.impl.light_effects import Glow
from vidkit.fx.impl.warp_fields import WaveField
from vidkit.scene import AdjustSpec, AdjustmentLayer, GroupLayer
from tests.regression.test_regression_epic036_review import _Flat, make_ctx


def _draw(layer, size=(40, 40), at=0.5, clear=False):
    f = PillowCanvasFactory()
    canvas = f.create_clear(size) if clear else f.create(size, (0, 0, 255))
    layer.draw(canvas, at, make_ctx())
    return canvas.image


class TestVk142Group(unittest.TestCase):
    def test_vk142_a_filter_in_a_group_leaves_what_is_outside_the_group(self):
        """VK-142: brightness 0 inside a group blacks out the group's red box only; the blue frame around it stays blue."""
        img = _draw(GroupLayer(Span(0.0, 2.0), [_Flat((255, 0, 0, 255), (0, 0, 9, 9)), AdjustmentLayer(Span(0.0, 2.0), AdjustSpec(brightness=0.0))]))
        self.assertEqual(img.getpixel((30, 30)), (0, 0, 255, 255))
        self.assertEqual(img.getpixel((3, 3)), (0, 0, 0, 255))

    def test_vk142_adjust_keeps_the_transparency_of_a_clear_sheet(self):
        """VK-142: an adjust over a clear sheet leaves the empty parts clear, not black."""
        img = _draw(GroupLayer(Span(0.0, 2.0), [_Flat((255, 0, 0, 255), (0, 0, 9, 9)), AdjustmentLayer(Span(0.0, 2.0), AdjustSpec(brightness=0.5))]), clear=True)
        self.assertEqual(img.getpixel((30, 30))[3], 0)
        self.assertEqual(img.getpixel((3, 3))[3], 255)

    def test_vk142_warp_keeps_the_transparency_of_a_clear_sheet(self):
        """VK-142: a warp over a clear sheet leaves the far corner clear."""
        img = _draw(GroupLayer(Span(0.0, 2.0), [_Flat((255, 0, 0, 255), (0, 0, 9, 9)), WarpLayer(Span(0.0, 2.0), WaveField(0.02, 2.0, 1.0))]), clear=True)
        self.assertEqual(img.getpixel((38, 38))[3], 0)

    def test_vk142_glow_spreads_past_the_shape_that_made_it(self):
        """VK-142: a glow on a bright box lights pixels beyond the box, and they are no longer fully transparent."""
        shape = _Flat((255, 255, 255, 255), (15, 15, 25, 25))
        img = _draw(GroupLayer(Span(0.0, 2.0), [shape, EffectLayer(Span(0.0, 2.0), [Glow(8.0, 1.0, 100.0)])]), clear=True)
        self.assertGreater(img.getpixel((29, 20))[3], 0)

    def test_vk142_group_bounds_are_the_union_of_its_layers(self):
        """VK-142: the group reports one box around its children (used by the transform tile and lint)."""
        from vidkit.core import Rect

        class B(_Flat):
            def bounds(self, t, ctx, size):
                return Rect(*self._box)
        g = GroupLayer(Span(0.0, 2.0), [B((1, 1, 1, 255), (2, 3, 6, 7)), B((1, 1, 1, 255), (10, 1, 12, 9))])
        self.assertEqual(g.bounds(0.5, make_ctx(), (40, 40)), Rect(2, 1, 12, 9))

    def test_vk142_blur_in_a_group_keeps_the_colour_of_a_soft_edge(self):
        """VK-142: a white box blurred on a clear sheet keeps white at its soft edge (alpha-weighted), not grey from the transparent black around it."""
        img = _draw(GroupLayer(Span(0.0, 2.0), [_Flat((255, 255, 255, 255), (12, 12, 28, 28)), AdjustmentLayer(Span(0.0, 2.0), AdjustSpec(blur=3.0))]), clear=True)
        r, g, b, a = img.getpixel((12, 20))
        self.assertTrue(0 < a < 255 and min(r, g, b) > 240, (r, g, b, a))

    def test_vk142_a_group_without_a_box_of_its_own_filter_still_has_the_box_of_its_layers(self):
        """VK-142: a group of a boxed layer and a filter reports the boxed layer's box, so a motion scales it about its own centre."""
        from vidkit.core import Rect

        class B(_Flat):
            def bounds(self, t, ctx, size):
                return Rect(*self._box)
        g = GroupLayer(Span(0.0, 2.0), [B((1, 1, 1, 255), (2, 3, 6, 7)), AdjustmentLayer(Span(0.0, 2.0), AdjustSpec(brightness=0.9))])
        self.assertEqual(g.bounds(0.5, make_ctx(), (40, 40)), Rect(2, 3, 6, 7))

    def test_vk142_canvas_replace_keeps_alpha_only_on_a_clear_canvas(self):
        """VK-142: `Canvas.replace` keeps the alpha of a clear canvas, forces 255 on an opaque one, and refuses another size."""
        from PIL import Image
        f = PillowCanvasFactory()
        half = Image.new("RGBA", (4, 4), (9, 9, 9, 100))
        clear, opaque = f.create_clear((4, 4)), f.create((4, 4), (0, 0, 0))
        clear.replace(half); opaque.replace(half)
        self.assertEqual((clear.image.getpixel((0, 0))[3], opaque.image.getpixel((0, 0))[3]), (100, 255))
        with self.assertRaises(ValueError):
            clear.replace(Image.new("RGBA", (2, 2)))

    def test_vk142_lint_sees_the_layers_inside_a_group(self):
        """VK-142: `items()` lists a group's children too, so rules that read `source`, `text` or `bounds` do not miss them."""
        from vidkit.core import Composition
        from vidkit.qa.impl.timeline import items
        from vidkit.scene import LayeredScene
        inner = _Flat((255, 0, 0, 255), (0, 0, 9, 9))
        scene = LayeredScene("SC-1", Composition(40, 40, 10, 2.0), (GroupLayer(Span(0.0, 2.0), [inner]),))
        self.assertIn(inner, [i.layer for i in items(scene)])


if __name__ == "__main__":
    unittest.main()
