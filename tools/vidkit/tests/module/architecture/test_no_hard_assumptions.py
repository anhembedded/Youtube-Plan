"""D-076: the code does not carry a channel's frame size or file-size cap as a constant.

A frame size (1080, 1920 ...) or the 50 MiB cap of the repo's files may appear only where the exception list says, each with its reason. The list
may only shrink; adding to it needs the owner.
"""
import ast
import unittest

from tests.module.architecture.source_tree import PKG, py_files

SIZES = {720, 1080, 1280, 1920, 2160, 3840}
CAP = 50 * 1024 * 1024

# (file relative to vidkit/, value) -> reason
EXCEPTIONS = {
    ("core/models/types.py", 1080): "Theme default reference width: a value of the profile, overridable",
    ("core/models/types.py", 1920): "Theme default reference height: a value of the profile, overridable",
    ("project/impl/cli.py", 1080): "demo command default width; --width overrides it",
    ("project/impl/cli.py", 1920): "demo command default height; --height overrides it",
    ("project/impl/amn_fx_demo_specs.py", 1280): "a coordinate in a demo picture (pixels of the museum photo), not a frame size",
    ("project/impl/amn_fx_demo_specs.py", 1920): "the height of the demo map picture in picture pixels, not a frame size",
    ("project/impl/fx_demo_cli.py", 720): "fx-demos default width; --width overrides it",
    ("project/impl/fx_demo_cli.py", 1280): "fx-demos default height; --height overrides it",
    ("project/impl/cli.py", CAP): "the repo's file cap (D-028), chosen at the composition root and handed to the image store",
}


def fold(node):
    """The integer value of a constant or a product of constants, else None."""
    if isinstance(node, ast.Constant) and isinstance(node.value, int) and not isinstance(node.value, bool):
        return node.value
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mult):
        a, b = fold(node.left), fold(node.right)
        return a * b if a is not None and b is not None else None
    return None


def found() -> set[tuple[str, int]]:
    out = set()
    for path in py_files(PKG):
        rel = path.relative_to(PKG).as_posix()
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            value = fold(node)
            if value is not None and (value in SIZES or value == CAP):
                out.add((rel, value))
    return out


class TestNoHardAssumptions(unittest.TestCase):
    def test_no_frame_size_or_file_cap_outside_the_exception_list(self):
        """D-076: a frame size or the 50 MiB cap in the code must be on the exception list; a listed exception that is gone must be removed."""
        seen = found()
        self.assertEqual(sorted(seen - set(EXCEPTIONS)), [], "a channel number in the code: make it a parameter or a rule (D-076)")
        self.assertEqual(sorted(set(EXCEPTIONS) - seen), [], "an exception that no longer exists: remove it (the list only shrinks)")
