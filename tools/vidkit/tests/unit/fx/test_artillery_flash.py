"""Tests for ArtilleryFlash (FX-25) (EPIC-018D)."""
from __future__ import annotations

import unittest

from tests.fakes.doubles import make_ctx
from vidkit.core import PillowCanvas, VidkitError
from vidkit.fx import ArtilleryFlash
from vidkit.project.impl.layer_factories import ArtilleryFlashFactory, standard_layer_registry
from vidkit.project.impl.scene_file_reader import parse_layer_spec
from vidkit.project.models.video_build import SceneScope


class TestArtilleryFlash(unittest.TestCase):
    def test_intensity_peaks_at_burst_and_decays(self):
        layer = ArtilleryFlash([1.0, 2.0], (0.0, 3.0), peak=0.6, decay=0.4, edge=0.1)
        self.assertEqual(layer.intensity(0.5), 0.0)
        self.assertAlmostEqual(layer.intensity(1.0), 0.6, places=6)
        self.assertAlmostEqual(layer.intensity(1.2), 0.15, places=6)
        self.assertEqual(layer.intensity(1.5), 0.0)

    def test_draw_brightens_canvas_and_clear_cache_empties_store(self):
        ctx = make_ctx()
        layer = ArtilleryFlash([1.0], (0.0, 3.0), peak=0.8, decay=0.4)
        c_dark = PillowCanvas((160, 90), (10, 10, 10))
        c_flash = PillowCanvas((160, 90), (10, 10, 10))
        layer.draw(c_dark, 0.5, ctx)
        layer.draw(c_flash, 1.0, ctx)
        self.assertEqual(c_dark.image.getpixel((80, 40)), (10, 10, 10, 255))
        self.assertGreater(c_flash.image.getpixel((80, 40))[0], 10)
        self.assertEqual(len(layer._cache), 1)
        layer.clear_cache()
        self.assertEqual(len(layer._cache), 0)

    def test_invalid_params_raise_vidkit_error(self):
        for kwargs in (
            {"bursts": []},
            {"bursts": [1.0], "peak": 0.0},
            {"bursts": [1.0], "decay": 0.0},
            {"bursts": [1.0], "center": (1.5, 0.5)},
        ):
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(VidkitError):
                    ArtilleryFlash(span=(0.0, 3.0), **kwargs)

    def test_factory_and_registry_build_artillery_flash(self):
        class _M:
            def at(self, s, x):
                if isinstance(x, dict):
                    assert "say" in x
                    return 1.2
                return float(x)

        spec = parse_layer_spec({"fx": "FX-25", "span": [0.0, 3.0], "bursts": [{"say": "fire"}, 2.1], "peak": 0.7})
        scope = SceneScope(name="SC-1", source="", seconds=3.0, size=(1920, 1080), pictures={},
                           cameras={}, sampler=None, blender=None, camera_factory=None, moment=_M())
        layer = ArtilleryFlashFactory().make(spec, scope)
        self.assertIsInstance(layer, ArtilleryFlash)
        self.assertEqual(layer._bursts, (1.2, 2.1))
        self.assertIn("FX-25", standard_layer_registry().names())
