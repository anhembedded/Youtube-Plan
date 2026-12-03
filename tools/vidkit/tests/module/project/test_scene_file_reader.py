"""Unit tests for SceneFileReader (EPIC-016D, AC1, AC2, AC3, VK-42)."""
import json
import tempfile
import unittest
from pathlib import Path

from vidkit.core import Reporter, VidkitError
from vidkit.project.impl.scene_file_reader import SceneFileReader
from vidkit.project.models.scene_model import SceneFileSpec


class DummyReporter(Reporter):
    def __init__(self) -> None:
        self.warnings: list[str] = []
        self.infos: list[str] = []

    def info(self, message: str) -> None:
        self.infos.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)


class TestSceneFileReader(unittest.TestCase):
    def setUp(self) -> None:
        self.reader = SceneFileReader()

    def test_reads_valid_scene_file_with_default_version_one(self):
        content = {
            "tail": 0.5,
            "pictures": {"VA-01": "img01.png"},
            "scenes": [
                {
                    "name": "SC-1",
                    "cameras": {
                        "main": {"picture": "VA-01", "keys": [{"t": 0.0, "x": 0.5, "y": 0.5, "w": 1.0}]}
                    },
                    "layers": [
                        {"fx": "FX-01", "picture": "VA-01", "dz": 0.04}
                    ]
                }
            ]
        }
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
            json.dump(content, f)
            p = Path(f.name)

        try:
            spec = self.reader.read(p, "en")
            self.assertIsInstance(spec, SceneFileSpec)
            self.assertEqual(spec.version, 1)
            self.assertEqual(spec.tail, 0.5)
            self.assertEqual(len(spec.scenes), 1)
            self.assertEqual(spec.scenes[0].name, "SC-1")
            self.assertEqual(len(spec.scenes[0].layers), 1)
            self.assertEqual(spec.scenes[0].layers[0].fx, "FX-01")
            self.assertEqual(spec.scenes[0].layers[0].dz, 0.04)
        finally:
            p.unlink()

    def test_reads_explicit_schema_version(self):
        content = {
            "$schema_version": 2,
            "pictures": {"VA-01": "img01.png"},
            "scenes": [{"name": "SC-1", "layers": []}]
        }
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
            json.dump(content, f)
            p = Path(f.name)

        try:
            spec = self.reader.read(p, "en")
            self.assertEqual(spec.version, 2)
        finally:
            p.unlink()

    def test_non_string_effect_name_is_a_diagnostic_not_a_registry_type_error(self):
        """VK-149, N7: an unhashable `fx` value is rejected with an actionable validation error."""
        content = {"pictures": {}, "scenes": [{"name": "SC-1", "layers": [{"fx": ["invalid"]}]}]}
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
            json.dump(content, f)
            path = Path(f.name)
        try:
            with self.assertRaises(VidkitError) as cm:
                self.reader.read(path, "en")
            self.assertIn("fx` must be a string", str(cm.exception))
            self.assertIn("write an effect name", str(cm.exception))
        finally:
            path.unlink()

    def test_reports_typo_warnings_with_closest_match(self):
        reporter = DummyReporter()
        content = {
            "pictrues": {"VA-01": "img01.png"},  # Top-level typo
            "pictures": {"VA-01": "img01.png"},
            "scenes": [
                {
                    "name": "SC-1",
                    "cameras": {
                        "main": {"picture": "VA-01", "keys": []}
                    },
                    "layers": [
                        {"fx": "FX-01", "picture": "VA-01", "dzz": 0.04}  # Layer typo
                    ]
                }
            ]
        }
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
            json.dump(content, f)
            p = Path(f.name)

        try:
            self.reader.read(p, "en", reporter=reporter)
            warns = " ".join(reporter.warnings)
            self.assertIn("pictures", warns)
            self.assertIn("did you mean", warns.lower())
        finally:
            p.unlink()

    def test_accumulates_all_errors_in_one_pass(self):
        # 3 intentional errors in scenes:
        # 1. Camera without picture
        # 2. Layer missing fx
        content = {
            "scenes": [
                {
                    "name": "SC-1",
                    "cameras": {
                        "main": {"keys": []}  # missing picture
                    },
                    "layers": [
                        {"picture": "VA-01"}  # missing fx
                    ]
                }
            ]
        }
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
            json.dump(content, f)
            p = Path(f.name)

        try:
            with self.assertRaises(VidkitError) as ctx:
                self.reader.read(p, "en")
            msg = str(ctx.exception)
            self.assertIn("camera 'main' has no picture", msg)
            self.assertIn("layer entry missing 'fx'", msg)
            self.assertIn("[layer 0]", msg)
            self.assertIn("key 'fx'", msg)
        finally:
            p.unlink()

    def test_vk_15_source_size_is_read_and_reaches_the_source_line_of_a_layer(self):
        """VK-15: `source_size` of the scene file (reference-frame units, default 30) sets the size of the source line; a vertical Short needs about 80 percent of the subtitle size (gulf-of-tonkin-1964, owner, 2026-11-19)."""
        from dataclasses import dataclass
        from vidkit.core import DictRegistry
        from vidkit.fx import SourceLineLayer
        from vidkit.project.contracts.video_builder import LayerFactory
        from vidkit.project.impl.project_scene_builder import ProjectSceneBuilder
        from vidkit.project.models.niche_pack import NichePack
        from vidkit.project.models.scene_model import BaseLayerSpec, SceneSpec

        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
            json.dump({"source_size": 68, "pictures": {}, "scenes": []}, f)
            p = Path(f.name)
        try:
            self.assertEqual(self.reader.read(p, "en").source_size, 68)
        finally:
            p.unlink()

        class Plain(LayerFactory):
            def make(self, spec, scope):
                return SourceLineLayer("x", (0.0, 1.0))

        layers = DictRegistry()
        layers.register("FX-PLAIN", Plain)
        builder = ProjectSceneBuilder(images=None, layers=layers, transitions=DictRegistry(), sampler=None, blender=None, cameras=None, scheduler=None, pack=NichePack("default"))
        scene = SceneSpec("SC-1", layers=(BaseLayerSpec("FX-PLAIN", source="Credit"),))
        @dataclass(frozen=True)
        class Scope:
            source: str
            source_size: int

        out = builder._entry_layers(scene, Scope("", 68))
        self.assertEqual(out[-1]._base, 68)
