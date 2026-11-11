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


def absolute_imports(tree):
    """Yield (module name after `vidkit.`, whole dotted path) for each absolute import of vidkit."""
    for node in ast.walk(tree):
        names = []
        if isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            names.append(node.module)
        elif isinstance(node, ast.Import):
            names += [a.name for a in node.names]
        for n in names:
            parts = n.split(".")
            if parts[0] == "vidkit" and len(parts) > 1:
                yield parts[1], n
