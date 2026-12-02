"""Unit tests for layers that follow other layers (VK-128, D-199 section 3.1)."""
import unittest

from vidkit.core import Span, VidkitError
from vidkit.scene import KeyframeLayerMotion, NullLayer, ParentLink, ParentedMotion, StandardParentRegistry

SPAN = Span(0.0, 2.0)
MOVE = KeyframeLayerMotion(((0.0, 0.0, 0.0, 1.0, 1.0, 0.0), (1.0, 100.0, 50.0, 2.0, 0.5, 90.0)))


class TestVk128Parenting(unittest.TestCase):
    def test_vk128_child_adds_parent_position_and_multiplies_scale_and_opacity(self):
        """VK-128: positions add, scales and opacities multiply, rotations add."""
        own = KeyframeLayerMotion(((0.0, 10.0, 0.0, 1.5, 0.5, 5.0),))
        dx, dy, sc, op, rot = ParentedMotion(own, MOVE, SPAN).sample(1.0, SPAN)
        self.assertEqual((dx, dy, sc, op, rot), (110.0, 50.0, 3.0, 0.25, 95.0))

    def test_vk128_offset_is_scaled_and_rotated_with_the_parent(self):
        """VK-128: an offset of (10, 0) on a parent turned 90 degrees and doubled lands at (0, 20) from the parent."""
        dx, dy, *_ = ParentedMotion(None, MOVE, SPAN, (10.0, 0.0)).sample(1.0, SPAN)
        self.assertAlmostEqual(dx, 100.0, places=6)
        self.assertAlmostEqual(dy, 70.0, places=6)

    def test_vk128_registry_chains_three_levels(self):
        """VK-128: a grandchild follows its parent's parent."""
        reg = StandardParentRegistry()
        reg.declare("a", MOVE, SPAN, "/0")
        reg.declare("b", reg.follow(ParentLink("b", "a"), None, "/1"), SPAN, "/1")
        c = reg.follow(ParentLink("c", "b"), None, "/2")
        self.assertEqual(c.sample(1.0, SPAN)[:2], (100.0, 50.0))

    def test_vk128_unknown_parent_names_the_pointer_and_the_fix(self):
        """VK-128: `follow` to a layer not declared earlier raises with the pointer and a fix."""
        reg = StandardParentRegistry()
        with self.assertRaises(VidkitError) as cm:
            reg.follow(ParentLink("x", "ghost"), None, "SC-1/layers/3")
        self.assertIn("SC-1/layers/3", str(cm.exception))
        self.assertIn("id: ghost", str(cm.exception.fix))

    def test_vk128_duplicate_id_is_an_error_with_a_fix(self):
        """VK-128: two layers with one id raise."""
        reg = StandardParentRegistry()
        reg.declare("a", None, SPAN, "/0")
        with self.assertRaises(VidkitError) as cm:
            reg.declare("a", None, SPAN, "/1")
        self.assertIn("/1", str(cm.exception))

    def test_vk128_null_layer_draws_nothing(self):
        """VK-128: a null layer has its span and shows no text."""
        layer = NullLayer(SPAN)
        self.assertEqual((layer.span, layer.text, layer.source), (SPAN, "", ""))


if __name__ == "__main__":
    unittest.main()
