"""Unit tests for animated `DiagonalSplitLayer.split_keys` (VK-170, PRO-014)."""
from __future__ import annotations

import unittest

from PIL import Image

from tests.fakes.doubles import make_ctx
from vidkit.comic import ComicError, DiagonalSplitLayer, SplitKeyframe
from vidkit.core import Picture, PillowCanvas, Span


class Vk170AnimatedDiagonalSplitTests(unittest.TestCase):
    """VK-170: animated `DiagonalSplitLayer.split_keys` interpolation and validation."""
    def setUp(self) -> None:
        self.left = Picture(Image.new("RGBA", (64, 64), (200, 50, 50, 255)), (200, 50, 50))
        self.right = Picture(Image.new("RGBA", (64, 64), (50, 50, 200, 255)), (50, 50, 200))
        self.ctx = make_ctx()

    def test_split_keyframe_validation(self) -> None:
        with self.assertRaises(ComicError):
            SplitKeyframe(-0.1, 0.5, 0.5)
        with self.assertRaises(ComicError):
            SplitKeyframe(0.2, 1.2, 0.5)
        with self.assertRaises(ComicError):
            SplitKeyframe(0.2, 0.5, 0.5, "bounce")
        with self.assertRaises(ComicError):
            SplitKeyframe.from_mapping({"at": "bad", "split_top_x": 0.5, "split_bottom_x": 0.5})

    def test_static_backward_compatibility(self) -> None:
        layer = DiagonalSplitLayer(self.left, self.right, 0.6, 0.4, Span(0.0, 1.0))
        self.assertEqual(layer.panel_polygon(0.5, (100, 100))[0], (60.0, 0.0))

    def test_animated_reveal_and_expansion(self) -> None:
        keys = (
            SplitKeyframe(0.0, 1.0, 1.0, "linear"),
            SplitKeyframe(0.5, 0.5, 0.5, "linear"),
            SplitKeyframe(0.95, 0.0, 0.0, "linear"),
        )
        layer = DiagonalSplitLayer(self.left, self.right, span=Span(1.0, 2.0), split_keys=keys)

        c0 = PillowCanvas((64, 64), (0, 0, 0))
        layer.draw(c0, 1.0, self.ctx)
        self.assertEqual(c0.image.getpixel((32, 32))[:3], (200, 50, 50))

        c1 = PillowCanvas((64, 64), (0, 0, 0))
        layer.draw(c1, 1.5, self.ctx)
        self.assertEqual(c1.image.getpixel((8, 32))[:3], (200, 50, 50))
        self.assertEqual(c1.image.getpixel((56, 32))[:3], (50, 50, 200))

        c2 = PillowCanvas((64, 64), (0, 0, 0))
        layer.draw(c2, 1.99, self.ctx)
        self.assertEqual(c2.image.getpixel((32, 32))[:3], (50, 50, 200))


if __name__ == "__main__":
    unittest.main()
