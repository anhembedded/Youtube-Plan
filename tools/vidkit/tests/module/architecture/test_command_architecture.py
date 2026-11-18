"""Architecture tests for EPIC-016C: 0 adapter instantiations in command classes, 0 late imports, 0 private cross-file imports."""
from __future__ import annotations

import ast
from pathlib import Path
import unittest

IMPL_DIR = Path(__file__).resolve().parents[3] / "vidkit" / "project" / "impl"

ADAPTER_CLASSES = {
    "JsonProjectLoader",
    "JsonNichePackLoader",
    "FileProjectChecker",
    "JsonBuildManifest",
    "FfmpegMeter",
    "FallbackProbe",
    "FfmpegSoundMixer",
    "FfmpegFrameGrabber",
    "FileProjectScaffolder",
    "FileNextStepAdvisor",
    "FfprobeProbe",
    "FfmpegInfoProbe",
    "FfmpegTrackCutter",
}


class TestCommandArchitecture(unittest.TestCase):
    """Architecture rules enforcing clean OOP commands and single composition root (EPIC-016C, CR-5)."""

    def test_zero_adapter_instantiations_inside_command_classes(self):
        """CR-5: Command classes receive adapters via constructor injection, zero inside methods."""
        violations = []
        for py_path in IMPL_DIR.glob("*_cli.py"):
            tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef) and node.name.startswith("Standard"):
                    for child in ast.walk(node):
                        if isinstance(child, ast.FunctionDef) and child.name == "run":
                            for call in ast.walk(child):
                                if isinstance(call, ast.Call) and isinstance(call.func, ast.Name):
                                    if call.func.id in ADAPTER_CLASSES:
                                        violations.append(f"{py_path.name}:{node.name}.{child.name} creates {call.func.id}")
        self.assertEqual(violations, [], f"Found adapter instantiations in command classes: {violations}")

    def test_zero_private_name_imports_cross_file_in_project_impl(self):
        """CR-5: No file in project/impl imports private names (starting with _) from other files."""
        violations = []
        for py_path in IMPL_DIR.glob("*.py"):
            tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))
            for node in ast.walk(tree):
                if isinstance(node, ast.ImportFrom):
                    for alias in node.names:
                        if alias.name.startswith("_") and not alias.name.startswith("__"):
                            violations.append(f"{py_path.name} imports private name {alias.name} from {node.module}")
        self.assertEqual(violations, [], f"Found private imports cross-file: {violations}")

    def test_zero_late_imports_in_command_methods(self):
        """CR-5: Methods of command classes have no late imports."""
        violations = []
        for py_path in IMPL_DIR.glob("*_cli.py"):
            tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef) and node.name.startswith("Standard"):
                    for child in ast.walk(node):
                        if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                            for inner in ast.walk(child):
                                if isinstance(inner, (ast.Import, ast.ImportFrom)):
                                    violations.append(f"{py_path.name}:{node.name}.{child.name} has late import at line {inner.lineno}")
        self.assertEqual(violations, [], f"Found late imports in command methods: {violations}")
