"""Module test: the scene `title` takes an optional `size` (owner, 2026-11-15: text without a box, smaller, covers less of the picture)."""
import unittest

from tests.fakes.doubles import make_ctx
from vidkit.core import PillowCanvas
from vidkit.fx import TextLayer


class TestTitleSize(unittest.TestCase):
    def test_a_smaller_base_size_draws_a_smaller_title(self):
        """A smaller `base_size` gives a title with a smaller ink box on the same frame."""
        ctx = make_ctx()
        boxes = []
        for size in (64, 44):
            layer = TextLayer("THÁI SƠN", (0.0, 3.0), 0.3, size)
            canvas = PillowCanvas((1080, 1920), (120, 120, 120))
            layer.draw(canvas, 1.5, ctx)
            boxes.append(layer.bounds(1.5, ctx, (1080, 1920)))
        self.assertLess(boxes[1].x1 - boxes[1].x0, boxes[0].x1 - boxes[0].x0)
