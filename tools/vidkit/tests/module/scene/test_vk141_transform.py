"""VK-141 (D-200): one transform per layer, scaled and turned about the layer's own centre, with every motion source composed once."""
import unittest

from PIL import Image, ImageChops

from vidkit.core import PillowCanvasFactory, Rect, Span
from vidkit.scene import AnimatedLayer, ComposedMotion, KeyframeLayerMotion, ParentLink, StandardParentRegistry
from tests.regression.test_regression_epic036_review import _Flat, make_ctx


class _Box(_Flat):
    def bounds(self, t, ctx, size):
        return Rect(*self._box)


def _key(dx=0.0, dy=0.0, scale=1.0, opacity=1.0, rotate=0.0):
    return KeyframeLayerMotion(((0.0, dx, dy, scale, opacity, rotate),))


def _ink(layer, size=(200, 200), at=0.5):
    canvas = PillowCanvasFactory().create(size, (0, 0, 0))
    layer.draw(canvas, at, make_ctx())
    return canvas.image.convert("RGB").getbbox()


class TestVk141Transform(unittest.TestCase):
    def assertBox(self, got, want, tol=4):
        self.assertTrue(all(abs(a - b) <= tol for a, b in zip(got, want)), f"{got} is not within {tol} px of {want}")

    def test_vk141_scale_keeps_the_layer_centre(self):
        """VK-141: a 20 px box at the top-left, scaled by 2, grows to 40 px about its own centre (30,30), not about the frame centre."""
        self.assertBox(_ink(AnimatedLayer(_Box((255, 0, 0, 255), (20, 20, 40, 40)), _key(scale=2.0))), (10, 10, 50, 50))

    def test_vk141_rotation_keeps_the_layer_centre(self):
        """VK-141: a quarter turn of a wide box about its own centre swaps its width and height around (100,100)."""
        box = _ink(AnimatedLayer(_Box((255, 0, 0, 255), (60, 90, 140, 110)), _key(rotate=90.0)))
        self.assertBox(box, (90, 60, 110, 140))

    def test_vk141_composed_motion_adds_moves_and_multiplies_scales(self):
        """VK-141: positions add, scales and opacities multiply, in the order the sources are given."""
        m = ComposedMotion([_key(dx=10.0, scale=2.0, opacity=0.5), _key(dx=5.0, dy=2.0, scale=1.5, opacity=0.5)])
        self.assertEqual(m.sample(0.0, Span(0.0, 1.0)), (15.0, 2.0, 3.0, 0.25, 0.0))

    def test_vk141_child_follows_the_whole_motion_of_its_parent(self):
        """VK-141: a child follows the parent's composed motion (here two sources), not only its first."""
        reg = StandardParentRegistry()
        reg.declare("p", ComposedMotion([_key(dx=10.0), _key(dx=7.0)]), Span(0.0, 1.0), "/p")
        self.assertEqual(reg.follow(ParentLink("c", "p"), None, "/c").sample(0.0, Span(0.0, 1.0))[0], 17.0)

    def test_vk141_a_move_leaves_the_rest_of_the_frame_unchanged(self):
        """VK-141: only the tile that holds the layer is drawn; pixels far from it equal the frame without the layer."""
        canvas = PillowCanvasFactory().create((200, 200), (0, 0, 255))
        AnimatedLayer(_Box((255, 0, 0, 255), (20, 20, 40, 40)), _key(scale=1.2)).draw(canvas, 0.5, make_ctx())
        far = canvas.image.crop((120, 120, 200, 200))
        self.assertIsNone(ImageChops.difference(far, Image.new("RGBA", far.size, (0, 0, 255, 255))).getbbox())


if __name__ == "__main__":
    unittest.main()
