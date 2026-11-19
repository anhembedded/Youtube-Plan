"""The shared contract test of every Layer implementation (VK-47, part)."""
from vidkit.core import PillowCanvas, Span
from vidkit.scene import LayerKind

from tests.fakes.doubles import make_ctx


class LayerContract:
    """Mix into a TestCase and set `make_layer()`."""

    def make_layer(self):
        raise NotImplementedError

    def test_layer_contract_for_every_layer_kind(self):
        layer = self.make_layer()
        self.assertIsInstance(layer.kind, LayerKind)
        self.assertIsInstance(layer.span, Span)
        start, end = layer.span
        self.assertLess(start, end)
        if layer.kind == LayerKind.IMAGE:
            self.assertEqual(layer.text, "")        # an empty source is a lint finding (LINT-SOURCE-LINE), not a contract breach
        else:
            self.assertEqual(layer.source, "")
        a, b = PillowCanvas((60, 100)), PillowCanvas((60, 100))
        t = (start + end) / 2
        layer.draw(a, t, make_ctx())
        layer.draw(b, t, make_ctx())
        self.assertEqual(a.image.tobytes(), b.image.tobytes(), "draw must not change state shared between calls")
