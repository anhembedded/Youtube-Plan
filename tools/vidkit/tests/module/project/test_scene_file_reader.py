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
