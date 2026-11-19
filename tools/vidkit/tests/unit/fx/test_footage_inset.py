"""Tests for FootageLayer inset corner rect mode (EPIC-018B)."""
from __future__ import annotations

import unittest

from tests.fakes.doubles import FakeFootageSource, flat_footage, make_ctx
from vidkit.core import PaddedLanczosSampler, PillowCanvas, VidkitError
from vidkit.fx import FootageLayer
from vidkit.project.impl.layer_factories import FootageFactory
from vidkit.project.impl.scene_file_reader import parse_layer_spec
from vidkit.project.models.video_build import SceneScope


class TestFootageInset(unittest.TestCase):
    def test_rect_none_preserves_full_frame_output_byte_for_byte(self):
        ctx = make_ctx()
        clip = flat_footage([(180, 140, 90)] * 20)
        samp = PaddedLanczosSampler()
        l1 = FootageLayer(clip, samp, "NARA", (0.0, 2.0))
        l2 = FootageLayer(clip, samp, "NARA", (0.0, 2.0), rect=None)
        c1, c2 = PillowCanvas((160, 90), (0, 0, 0)), PillowCanvas((160, 90), (0, 0, 0))
        l1.draw(c1, 0.5, ctx)
        l2.draw(c2, 0.5, ctx)
        self.assertEqual(c1.image.tobytes(), c2.image.tobytes())

    def test_rect_draws_only_inside_inset_and_preserves_background(self):
        ctx = make_ctx()
        clip = flat_footage([(200, 50, 50)] * 20)
        layer = FootageLayer(clip, PaddedLanczosSampler(), "NARA", (0.0, 2.0), rect=(0.6, 0.1, 0.9, 0.4), border=True)
        canvas = PillowCanvas((200, 100), (10, 20, 30))
        layer.draw(canvas, 0.5, ctx)
        self.assertEqual(canvas.image.getpixel((10, 10)), (10, 20, 30, 255))
        self.assertEqual(canvas.image.getpixel((150, 25)), (200, 50, 50, 255))
        self.assertEqual(canvas.image.getpixel((120, 10))[:3], ctx.theme.accent)

    def test_invalid_rect_raises_vidkit_error(self):
        clip = flat_footage([(100, 100, 100)] * 10)
        for bad in ((0.8, 0.1, 0.5, 0.4), (-0.1, 0.1, 0.5, 0.4), (0.1, 0.1, 1.2, 0.4)):
            with self.subTest(bad=bad):
                with self.assertRaises(VidkitError) as caught:
                    FootageLayer(clip, PaddedLanczosSampler(), "NARA", (0.0, 2.0), rect=bad)
                self.assertIn("FX-17", str(caught.exception))

    def test_footage_factory_reads_rect_and_border(self):
        class _M:
            def at(self, s, x): return float(x)
        spec = parse_layer_spec({"fx": "FX-17", "clip": "VA-01", "span": [0.0, 2.0], "rect": [0.65, 0.08, 0.94, 0.36], "border": False})
        scope = SceneScope(name="SC-1", source="NARA", seconds=4.0, size=(1920, 1080), pictures={}, cameras={},
                           sampler=PaddedLanczosSampler(), blender=None, camera_factory=None, moment=_M(),
                           clips={"VA-01": "c.mp4"}, footage=FakeFootageSource(), fps=10)
        layer = FootageFactory().make(spec, scope)
        self.assertEqual(layer._rect, (0.65, 0.08, 0.94, 0.36))
        self.assertFalse(layer._border)

    def test_bounds_and_kind_for_inset_vs_full_frame(self):
        from vidkit.core import Rect
        from vidkit.scene import LayerKind
        ctx = make_ctx()
        clip = flat_footage([(100, 100, 100)] * 10)
        full = FootageLayer(clip, PaddedLanczosSampler(), "NARA", (0.0, 2.0))
        inset_nosrc = FootageLayer(clip, PaddedLanczosSampler(), "", (0.0, 2.0), rect=(0.5, 0.1, 0.9, 0.5))
        self.assertEqual(full.kind, LayerKind.IMAGE)
        self.assertEqual(inset_nosrc.kind, LayerKind.OVERLAY)
        self.assertEqual(full.bounds(1.0, ctx, (200, 100)), Rect(0, 0, 200, 100))
        self.assertEqual(inset_nosrc.bounds(1.0, ctx, (200, 100)), Rect(100, 10, 180, 50))
        self.assertIsNone(inset_nosrc.bounds(3.0, ctx, (200, 100)))

    def test_scene_file_reader_reads_fx17_inset_without_warnings(self):
        import json, tempfile
        from pathlib import Path
        from vidkit.project.impl.scene_file_reader import SceneFileReader
        class _Rep:
            def __init__(self): self.warnings = []
            def warn(self, msg): self.warnings.append(msg)
        rep = _Rep()
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "scenes.json"
            p.write_text(json.dumps({
                "pictures": {},
                "clips": {"VA-01": "c.mp4"},
                "scenes": [{"name": "SC-1", "layers": [{"fx": "FX-17", "clip": "VA-01", "from": 0.5, "push": 0.02, "grain": 0.05, "vignette": 0.2, "fit": "cover", "rect": [0.6, 0.1, 0.9, 0.4], "border": True}]}],
            }), encoding="utf-8")
            SceneFileReader().read(p, "en", reporter=rep)
        self.assertEqual(rep.warnings, [])
