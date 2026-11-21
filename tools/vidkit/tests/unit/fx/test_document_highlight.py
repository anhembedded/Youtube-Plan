"""Tests for DocumentHighlight (FX-24) and HighlightMark (EPIC-018C)."""
from __future__ import annotations

import unittest

from tests.fakes.doubles import FakeCamera, make_ctx
from vidkit.core import PillowCanvas, VidkitError
from vidkit.fx import DocumentHighlight, HighlightMark
from vidkit.project.impl.layer_factories import DocumentHighlightFactory, standard_layer_registry
from vidkit.project.impl.scene_file_reader import parse_layer_spec
from vidkit.project.models.video_build import SceneScope


class TestDocumentHighlight(unittest.TestCase):
    def test_underline_highlight_and_box_draw_only_when_active(self):
        ctx = make_ctx()
        cam = FakeCamera()
        for kind in ("underline", "highlight", "box"):
            with self.subTest(kind=kind):
                layer = DocumentHighlight(cam, [HighlightMark((50, 50, 200, 90), start=0.5, until=2.5, kind=kind, grow=0.4)], (0.0, 3.0))
                c_before = PillowCanvas((270, 480), (20, 20, 20))
                layer.draw(c_before, 0.2, ctx)
                self.assertEqual(c_before.image.getpixel((100, 70)), (20, 20, 20, 255))

                c_active = PillowCanvas((270, 480), (20, 20, 20))
                layer.draw(c_active, 1.2, ctx)
                self.assertNotEqual(c_before.image.tobytes(), c_active.image.tobytes())

    def test_invalid_inputs_raise_vidkit_error(self):
        cam = FakeCamera()
        with self.assertRaises(VidkitError):
            HighlightMark((200, 100, 100, 200))
        with self.assertRaises(VidkitError):
            HighlightMark((10, 10, 50, 50), kind="circle")
        with self.assertRaises(VidkitError):
            HighlightMark((10, 10, 50, 50), start=2.0, until=1.0)
        with self.assertRaises(VidkitError):
            DocumentHighlight(cam, [], (0.0, 2.0))
        with self.assertRaises(VidkitError):
            DocumentHighlight(cam, [HighlightMark((10, 10, 50, 50))], (0.0, 2.0), dim=1.5)

    def test_factory_and_registry_build_document_highlight(self):
        class _M:
            def at(self, s, x):
                if isinstance(x, dict):
                    assert "say" in x
                    return 0.5
                return float(x)

        spec = parse_layer_spec({
            "fx": "FX-24",
            "camera": "CAM",
            "span": [0.0, 3.0],
            "marks": [{"box": [40, 40, 180, 80], "start": {"say": "NSA"}, "kind": "highlight"}],
        })
        scope = SceneScope(name="SC-1", source="NSA", seconds=3.0, size=(1920, 1080), pictures={},
                           cameras={"CAM": FakeCamera()}, sampler=None, blender=None, camera_factory=None, moment=_M())
        layer = DocumentHighlightFactory().make(spec, scope)
        self.assertIsInstance(layer, DocumentHighlight)
        self.assertEqual(layer._marks[0].start, 0.5)
        self.assertIn("FX-24", standard_layer_registry().names())

    def test_dim_cutout_and_instant_grow_and_factory_errors(self):
        ctx = make_ctx()
        layer = DocumentHighlight(FakeCamera(), [HighlightMark((40, 40, 120, 80), start=0.0, grow=0.0, kind="box")], (0.0, 2.0), dim=0.5)
        c = PillowCanvas((200, 200), (100, 100, 100))
        layer.draw(c, 0.5, ctx)
        self.assertLess(c.image.getpixel((10, 10))[0], 80)
        self.assertEqual(c.image.getpixel((80, 60)), (100, 100, 100, 255))
        scope = SceneScope(name="SC-1", source="NSA", seconds=2.0, size=(1920, 1080), pictures={}, cameras={}, sampler=None, blender=None, camera_factory=None, moment=None)
        # a camera is optional since VK-81 (marks then sit in frame space); an unknown camera and a missing `marks` are still errors
        for bad in ({"fx": "FX-24", "camera": "NOPE", "marks": [{"box": [0, 0, 10, 10]}]}, {"fx": "FX-24", "camera": "CAM"}):
            with self.assertRaises(VidkitError):
                DocumentHighlightFactory().make(bad, scope)
