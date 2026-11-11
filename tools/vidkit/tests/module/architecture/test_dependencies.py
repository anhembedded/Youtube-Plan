import ast
import unittest

from tests.module.architecture.source_tree import MODULES, absolute_imports, module_of, trees

# SAD section 4 as amended by D-072: an adapter imports the module that declares the abstract class it implements.
ALLOWED = {
    "core": set(), "scene": {"core"}, "fx": {"core", "scene"}, "niche": {"core", "scene", "fx"}, "qa": {"core", "scene"},
    "render": {"core", "scene"}, "assets": {"core", "niche"}, "media": {"core", "render", "qa"}, "audio": {"core"},
    "project": set(MODULES) - {"project"},
}
ADAPTERS = {"media", "assets", "audio"}               # concrete adapters: only `project` may import them


class TestDependencies(unittest.TestCase):
    def edges(self):
        found = set()
        for path, tree in trees():
            for target, dotted in absolute_imports(tree):
                if target in MODULES and target != module_of(path):
                    found.add((module_of(path), target, dotted, str(path)))
        return found

    def test_import_direction_has_no_cycle_or_backward_edge(self):
        """VK-43: every import between modules follows the allowed edges, goes through the module root, and the graph has no cycle."""
        bad = [e for e in self.edges() if e[1] not in ALLOWED[e[0]]]
        self.assertEqual(bad, [], "edges not allowed by the SAD")
        deep = [e for e in self.edges() if e[2] != f"vidkit.{e[1]}"]
        self.assertEqual(deep, [], "imports must go through the module root (code rules 1c)")
        graph = {m: {e[1] for e in self.edges() if e[0] == m} for m in MODULES}
        state = {}

        def visit(m):
            state[m] = 1
            for n in graph[m]:
                self.assertNotEqual(state.get(n), 1, f"cycle through {m} -> {n}")
                if n not in state:
                    visit(n)
            state[m] = 2
        for m in MODULES:
            if m not in state:
                visit(m)

    def test_concrete_adapters_imported_only_by_project(self):
        """VK-44: media, assets and audio are imported only by `project` (the composition root), never by a library module."""
        bad = [e for e in self.edges() if e[1] in ADAPTERS and e[0] != "project"]
        # `assets` imports `niche` and `media` imports `render`/`qa` to subclass their abstract classes: that is allowed, but nobody imports them back.
        self.assertEqual(bad, [])

    def test_nothing_imports_impl_except_the_module_root(self):
        """Code rules 1c: inside a module only its own `__init__.py` imports `impl`."""
        for path, tree in trees():
            if path.name == "__init__.py" and path.parent.name == module_of(path):
                continue
            if "impl" in path.parts:
                continue
            for node in ast.walk(tree):
                if isinstance(node, ast.ImportFrom) and node.level > 0 and node.module and node.module.split(".")[0] == "impl":
                    self.fail(f"{path} imports impl")
                if isinstance(node, ast.ImportFrom) and node.level > 0 and node.module and ".impl" in "." + node.module:
                    self.fail(f"{path} imports impl")

    def test_no_module_level_mutable_state(self):
        """VK-44: no module-level list, dict or set (except __all__)."""
        for path, tree in trees():
            for node in tree.body:
                if isinstance(node, (ast.Assign, ast.AnnAssign)):
                    value = node.value
                    targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                    names = [t.id for t in targets if isinstance(t, ast.Name)]
                    if "__all__" in names:
                        continue
                    mutable = isinstance(value, (ast.List, ast.Dict, ast.Set, ast.ListComp, ast.DictComp, ast.SetComp)) or (
                        isinstance(value, ast.Call) and getattr(value.func, "id", "") in {"list", "dict", "set"})
                    self.assertFalse(mutable, f"{path}: module-level mutable state {names}")
