"""Helpers that read the source tree of the package (used by the architecture tests)."""
import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]           # tools/vidkit
PKG = ROOT / "vidkit"
MODULES = sorted(p.name for p in PKG.iterdir() if p.is_dir() and (p / "__init__.py").exists())
LAYERS = ("contracts", "models", "impl")


def py_files(base: Path):
    return sorted(p for p in base.rglob("*.py") if "__pycache__" not in p.parts)


def module_of(path: Path) -> str:
    return path.relative_to(PKG).parts[0]


def trees():
    for p in py_files(PKG):
        if p.parent == PKG:
            continue                                  # vidkit/__init__.py and __main__.py
        yield p, ast.parse(p.read_text(encoding="utf-8"))


def imports(path: Path, tree):
    """Yield the dotted path of every import of `vidkit` code, absolute or relative, as `vidkit.<module>[.<deeper>]`.

    `from vidkit import media` yields `vidkit.media`; a relative import is resolved against the file's own package.
    """
    package = list(path.relative_to(PKG.parent).parent.parts)            # e.g. ['vidkit', 'fx', 'impl']
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name.split(".")[0] == "vidkit":
                    yield a.name
        elif isinstance(node, ast.ImportFrom):
            if node.level == 0:
                base = (node.module or "").split(".") if node.module else []
            else:
                base = package[:len(package) - (node.level - 1)] + ((node.module or "").split(".") if node.module else [])
            if not base or base[0] != "vidkit":
                continue
            if len(base) == 1:
                for a in node.names:
                    yield "vidkit." + a.name
            else:
                yield ".".join(base)


def all_classdefs(tree):
    """(node, is_top_level) for every class definition at any depth."""
    top = set(id(n) for n in tree.body if isinstance(n, ast.ClassDef))
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
            yield node, id(node) in top
