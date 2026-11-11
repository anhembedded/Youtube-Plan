import ast
import dataclasses
import importlib
import inspect
import unittest

from tests.module.architecture.source_tree import LAYERS, MODULES, PKG, py_files

MAX_FUNCTION_LINES = 40     # set at M0 from the measured code (longest function 22 lines); only ever lowered

# VK-49: the only classes that may be concrete-only. Adding to this list needs the owner (D-072).
DATA_ALLOWLIST = {
    "Composition": "immutable value", "Rect": "immutable value", "Picture": "immutable value", "Theme": "immutable value",
    "MediaFacts": "immutable value", "Ctx": "immutable value", "NicheProfile": "immutable value", "SingleObjectRequest": "immutable value",
    "BuildRequest": "immutable value", "BuildResult": "immutable value", "Dependencies": "immutable value", "Finding": "immutable value",
    "VidkitError": "exception", "AssetError": "exception", "FontNotFound": "exception", "ImageTooLarge": "exception",
    "MediaError": "exception", "LintFailed": "exception",
}


def classes_in(layer):
    """Yield (module, file, class) for every class defined in `<module>/<layer>/`."""
    for m in MODULES:
        for f in py_files(PKG / m / layer):
            if f.name == "__init__.py":
                continue
            name = ".".join(f.relative_to(PKG.parent).with_suffix("").parts)
            mod = importlib.import_module(name)
            for _, c in inspect.getmembers(mod, inspect.isclass):
                if c.__module__ == name:
                    yield m, f, c


class TestAbstractByDefault(unittest.TestCase):
    def test_every_behaviour_class_is_abstract_with_implementation_and_exceptions_listed(self):
        """VK-49: contracts hold abstract classes, impl classes implement one, models hold only listed values and errors."""
        abstract = []
        for m, f, c in classes_in("contracts"):
            self.assertTrue(inspect.isabstract(c), f"{f}: {c.__name__} in contracts/ must be abstract")
            abstract.append(c)
        self.assertTrue(abstract)
        for m, f, c in classes_in("impl"):
            self.assertTrue(any(issubclass(c, a) and c is not a for a in abstract), f"{f}: {c.__name__} implements no abstract class")
        for m, f, c in classes_in("models"):
            is_value = dataclasses.is_dataclass(c) and c.__dataclass_params__.frozen
            self.assertTrue(is_value or issubclass(c, Exception), f"{f}: {c.__name__} in models/ must be a frozen dataclass or an exception")
            self.assertIn(c.__name__, DATA_ALLOWLIST, f"{c.__name__} is concrete-only and not in the exception list (needs the owner)")

    def test_public_api_has_docstring_with_runnable_example(self):
        """VK-40: every public name has a docstring with a `>>>` example, and every example in the package runs."""
        import doctest
        import pkgutil
        failed = 0
        for m in MODULES:
            root = importlib.import_module(f"vidkit.{m}")
            for name in root.__all__:
                obj = getattr(root, name)
                if not (inspect.isclass(obj) or inspect.isfunction(obj)) or not obj.__module__.startswith("vidkit"):
                    continue
                self.assertTrue(obj.__doc__ and ">>>" in obj.__doc__, f"vidkit.{m}.{name} has no docstring example")
            for info in pkgutil.walk_packages(root.__path__, f"vidkit.{m}."):
                failed += doctest.testmod(importlib.import_module(info.name)).failed
        self.assertEqual(failed, 0)


class TestLayout(unittest.TestCase):
    def test_layout_one_level_per_directory_and_400_lines(self):
        """VK-50: a module root holds only __init__.py; sub-folders are contracts, models or impl; no file is over 400 lines."""
        for m in MODULES:
            root = PKG / m
            self.assertEqual(sorted(p.name for p in root.glob("*.py")), ["__init__.py"], f"{m}: the module root must hold only __init__.py")
            subs = {p.name for p in root.iterdir() if p.is_dir() and p.name != "__pycache__"}
            self.assertTrue(subs <= set(LAYERS), f"{m}: unexpected folders {subs - set(LAYERS)}")
            for s in subs:
                self.assertTrue((root / s / "__init__.py").exists(), f"{m}/{s} has no __init__.py")
                self.assertTrue([f for f in py_files(root / s) if f.name != "__init__.py"], f"{m}/{s} is empty")
        for f in py_files(PKG):
            for node in ast.walk(ast.parse(f.read_text(encoding="utf-8"))):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    self.assertLessEqual(node.end_lineno - node.lineno + 1, MAX_FUNCTION_LINES, f"{f}: {node.name} is too long")
        for base in (PKG, PKG.parent / "tests"):
            for f in py_files(base):
                self.assertLessEqual(len(f.read_text(encoding="utf-8").splitlines()), 400, f"{f} is over 400 lines")
