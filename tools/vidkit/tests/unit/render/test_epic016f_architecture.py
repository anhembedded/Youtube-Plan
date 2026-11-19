import inspect
import unittest
from pathlib import Path

import vidkit.core
import vidkit.render
from vidkit.core import ImageSampler, Picture
from vidkit.scene import Layer, Scene


class TestEpic016fArchitecture(unittest.TestCase):
    def test_cr5_zero_mutable_globals_in_core(self):
        """CR-5: 0 mutable globals in core (delete _picture_reducer and set_picture_reducer)."""
        types_mod = vidkit.core.models.types
        self.assertFalse(hasattr(types_mod, "_picture_reducer"))
        self.assertFalse(hasattr(types_mod, "set_picture_reducer"))
        self.assertFalse(hasattr(vidkit.core, "set_picture_reducer"))
        self.assertNotIn("set_picture_reducer", vidkit.core.__all__)
        self.assertNotIn("set_picture_reducer", types_mod.__all__)
        # Picture must be pure dataclass without custom __reduce__
        self.assertNotIn("__reduce__", Picture.__dict__)

    def test_cr5_zero_private_stdlib_usage(self):
        """CR-5: 0 internal CPython stdlib usage (no _mmap anywhere in vidkit source)."""
        root = Path(__file__).resolve().parents[3] / "vidkit"
        for py_file in root.rglob("*.py"):
            text = py_file.read_text(encoding="utf-8")
            self.assertNotIn("_mmap", text, f"Found private _mmap usage in {py_file}")

    def test_cr5_zero_reflection_by_attribute_name_in_render(self):
        """CR-5: 0 reflection on _cache or _work by string attribute name in render module."""
        render_root = Path(__file__).resolve().parents[3] / "vidkit" / "render"
        for py_file in render_root.rglob("*.py"):
            text = py_file.read_text(encoding="utf-8")
            self.assertNotIn('("_cache", "_work")', text, f"Found string attribute reflection in {py_file}")
            self.assertNotIn("('_cache', '_work')", text, f"Found string attribute reflection in {py_file}")

    def test_cr5_zero_swallowed_exceptions_in_render(self):
        """CR-5: 0 swallowed exceptions (except (OSError, Exception): return None)."""
        render_root = Path(__file__).resolve().parents[3] / "vidkit" / "render"
        for py_file in render_root.rglob("*.py"):
            text = py_file.read_text(encoding="utf-8")
            self.assertNotIn("except (OSError, Exception):", text, f"Found swallowed exception block in {py_file}")

    def test_clear_cache_contract_declarations(self):
        """Criterion 3: clear_cache exists on Layer, Scene, and ImageSampler."""
        self.assertTrue(callable(getattr(Layer, "clear_cache", None)))
        self.assertTrue(callable(getattr(Scene, "clear_cache", None)))
        self.assertTrue(callable(getattr(ImageSampler, "clear_cache", None)))
