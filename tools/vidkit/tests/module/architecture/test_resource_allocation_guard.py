"""AST guard enforcing ResourceBroker usage for host probing (EPIC-061, code rules §11)."""
from __future__ import annotations

import ast
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3] / "vidkit"

# Legacy pre-EPIC-061 call sites; this list may only shrink.
LEGACY_ALLOWLIST = {
    "media/impl/ffmpeg_frame_grabber.py",
    "media/impl/stem_accumulator_mixer.py",
    "project/impl/runtime.py",
    "project/impl/video_bench_cli.py",
    "render/impl/standard_benchmark_runner.py",
}

FORBIDDEN_ATTRS = {"cpu_count", "sched_getaffinity", "process_cpu_count"}
FORBIDDEN_MODULES = {"os", "multiprocessing"}


def _file_hits(path: Path) -> list[tuple[int, str]]:
    hits: list[tuple[int, str]] = []
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module in FORBIDDEN_MODULES:
            for alias in node.names:
                if alias.name in FORBIDDEN_ATTRS:
                    hits.append((node.lineno, f"from {node.module} import {alias.name}"))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if isinstance(node.func.value, ast.Name) and node.func.value.id in FORBIDDEN_MODULES and node.func.attr in FORBIDDEN_ATTRS:
                hits.append((node.lineno, f"{node.func.value.id}.{node.func.attr}()"))
    return hits


def _scan() -> tuple[list[tuple[str, int, str]], list[str]]:
    violations: list[tuple[str, int, str]] = []
    used_legacy: set[str] = set()
    for path in sorted(ROOT.rglob("*.py")):
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith("runtime/"):
            continue
        hits = _file_hits(path)
        if not hits:
            continue
        if rel in LEGACY_ALLOWLIST:
            used_legacy.add(rel)
        else:
            violations.extend((rel, ln, expr) for ln, expr in hits)
    stale = sorted(LEGACY_ALLOWLIST - used_legacy)
    return violations, stale


class TestResourceAllocationGuard(unittest.TestCase):
    def test_no_new_direct_os_cpu_probing_outside_runtime(self):
        """Code rules §11: new modules must obtain worker/memory limits from vidkit.runtime.ResourceBroker."""
        violations, stale = _scan()
        self.assertEqual(
            violations,
            [],
            "direct cpu_count()/sched_getaffinity() outside vidkit/runtime/: use ResourceBroker instead",
        )
        self.assertEqual(stale, [], "remove migrated files from LEGACY_ALLOWLIST (list may only shrink)")
