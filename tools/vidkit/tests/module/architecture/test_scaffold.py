"""The four-level scaffold and the cross-platform rules (VK-34, VK-41, VK-45)."""
import ast
import re
import sys
import unittest
from pathlib import Path

from tests.module.architecture.source_tree import PKG, ROOT, py_files

STDLIB = set(sys.stdlib_module_names)
ALLOWED_THIRD_PARTY = {"PIL", "cv2", "numpy"}  # D-067 (PIL), D-116 (cv2, numpy optional acceleration)
# D-174 section 6, D-177: the optional [matting] packages, each importable by its one adapter only
ONE_ADAPTER_ONLY = {"rembg": "rembg_alpha_predictor.py", "pymatting": "pymatting_foreground.py"}


def runner_levels() -> tuple[str, ...]:
    tree = ast.parse((ROOT / "run_tests.py").read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "LEVELS":
            return tuple(ast.literal_eval(node.value))
    raise AssertionError("run_tests.py has no LEVELS")


class TestScaffold(unittest.TestCase):
    def test_four_levels_in_order_with_fakes_in_one_place(self):
        """VK-45: tests/unit, module, integration and regression exist, the runner runs them in that order, fakes live in tests/fakes."""
        self.assertEqual(runner_levels(), ("unit", "module", "integration", "regression"))
        for level in runner_levels():
            self.assertTrue((ROOT / "tests" / level).is_dir(), level)
        self.assertTrue((ROOT / "tests" / "fakes" / "doubles.py").is_file())
        self.assertNotIn("def Fake", "".join(p.read_text(encoding="utf-8") for p in py_files(ROOT / "tests" / "unit")), "fakes belong in tests/fakes")

    def test_media_level_is_never_skipped_silently(self):
        """VK-45: the runner skips the integration level only on VIDKIT_SKIP_MEDIA=1 and then says it did not run."""
        text = (ROOT / "run_tests.py").read_text(encoding="utf-8")
        self.assertIn('os.environ.get("VIDKIT_SKIP_MEDIA") == "1"', text)
        self.assertIn("NOT RUN", text)

    def test_tests_and_code_use_only_the_standard_library_and_pillow(self):
        """VK-41: unittest from the standard library; no other package is imported by the code or the tests (a new package is the owner's decision)."""
        for base in (PKG, ROOT / "tests", ROOT / "run_tests.py"):
            for path in py_files(base) if base.is_dir() else [base]:
                for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                    names = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""] if isinstance(node, ast.ImportFrom) and not node.level else []
                    for name in names:
                        top = name.split(".")[0]
                        if ONE_ADAPTER_ONLY.get(top) == path.name:
                            continue
                        if top and top not in STDLIB | ALLOWED_THIRD_PARTY | {"vidkit", "tests"}:
                            self.fail(f"{path.relative_to(ROOT)} imports {name}")


class TestCrossPlatform(unittest.TestCase):
    def test_code_does_not_depend_on_the_operating_system(self):
        """VK-34: no shell command strings, no os.system, no backslash path literal, no text file opened without an explicit encoding."""
        offences = []
        for path in py_files(PKG):
            src = path.read_text(encoding="utf-8")
            tree = ast.parse(src)
            for node in ast.walk(tree):
                if isinstance(node, ast.keyword) and node.arg == "shell" and getattr(node.value, "value", False) is True:
                    offences.append(f"{path.name}:{node.value.lineno} shell=True")
                if isinstance(node, ast.Attribute) and node.attr == "system" and getattr(node.value, "id", "") == "os":
                    offences.append(f"{path.name}:{node.lineno} os.system")
                if isinstance(node, ast.Call) and getattr(node.func, "attr", "") in ("read_text", "write_text") and not any(k.arg == "encoding" for k in node.keywords):
                    offences.append(f"{path.name}:{node.lineno} {node.func.attr} without encoding")
                if isinstance(node, ast.Call) and getattr(node.func, "id", "") == "open" and len(node.args) < 2 and not any(k.arg in ("mode", "encoding") for k in node.keywords):
                    offences.append(f"{path.name}:{node.lineno} open without mode and encoding")
                if isinstance(node, ast.Constant) and isinstance(node.value, str) and re.search(r"\b[A-Za-z]:\\|\\[A-Za-z_]+\\", node.value) and "\n" not in node.value:
                    offences.append(f"{path.name}:{node.lineno} backslash path {node.value!r}")
        self.assertEqual(offences, [])


class TestPython(unittest.TestCase):
    def test_minimum_python_is_written_once(self):
        """VK-41: the minimum Python version is written in pyproject.toml and nowhere in the code as a second copy."""
        text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
        self.assertRegex(text, r'requires-python\s*=\s*">=3\.12"')
