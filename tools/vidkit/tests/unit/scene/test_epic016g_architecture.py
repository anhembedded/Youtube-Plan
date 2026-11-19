import ast
import unittest
from pathlib import Path

from vidkit.core import Span
from vidkit.fx import TextLayer
from vidkit.scene import Layer, LayerKind


class TestEpic016gArchitecture(unittest.TestCase):
    def test_cr5_zero_card_style_string_branching_in_fx(self):
        """CR-5, Criterion 3: 0 occurrences of card_style attribute branching inside fx module."""
        fx_root = Path(__file__).resolve().parents[3] / "vidkit" / "fx"
        for py_file in fx_root.rglob("*.py"):
            tree = ast.parse(py_file.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.Attribute) and node.attr == "card_style":
                    self.fail(f"Found card_style attribute access in {py_file}:{node.lineno}")

    def test_cr5_zero_concrete_pillow_canvas_imports_in_scene(self):
        """CR-5, Criterion 4: scene never imports concrete PillowCanvas from core."""
        scene_root = Path(__file__).resolve().parents[3] / "vidkit" / "scene"
        for py_file in scene_root.rglob("*.py"):
            tree = ast.parse(py_file.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.ImportFrom) and node.module and "vidkit.core" in node.module:
                    names = [alias.name for alias in node.names]
                    self.assertNotIn("PillowCanvas", names, f"Concrete PillowCanvas imported in {py_file}")
                    self.assertNotIn("PillowCanvasFactory", names, f"Concrete PillowCanvasFactory imported in {py_file}")

    def test_cr5_layer_kind_is_closed_enum_and_span_is_span(self):
        """CR-5, Criteria 1 & 2: Layer.kind is LayerKind and Layer.span is Span."""
        lyr = TextLayer("Hi", (0.0, 2.0))
        self.assertIsInstance(lyr.kind, LayerKind)
        self.assertIsInstance(lyr.span, Span)

        from tests.module.scene.layer_contract import LayerContract

        class UndeclaredKindLayer(Layer):
            kind = "undeclared"
            source = ""
            text = ""
            span = Span(0.0, 1.0)
            def draw(self, canvas, t, ctx): pass

        class Check(LayerContract, unittest.TestCase):
            def make_layer(self):
                return UndeclaredKindLayer()

        with self.assertRaises(AssertionError):
            Check("test_layer_contract_for_every_layer_kind").test_layer_contract_for_every_layer_kind()
