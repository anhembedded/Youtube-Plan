import ast
import unittest

from tests.module.architecture.source_tree import MODULES, imports, module_of, trees

# SAD section 4 as amended by D-072: an adapter imports the module that declares the abstract class it implements.
ALLOWED = {
    "core": set(), "runtime": set(), "scene": {"core"}, "fx": {"core", "scene"}, "comic": {"core", "scene"}, "niche": {"core", "scene", "fx"}, "qa": {"core", "scene", "comic"},
    "intent": {"core", "scene", "fx"}, "timeline": {"core"},
    "render": {"core", "scene"}, "assets": {"core", "niche", "comic"}, "media": {"core", "render", "qa", "audio", "scene"}, "audio": {"core"},
    "project": set(MODULES) - {"project"},
}
ADAPTERS = {"media", "assets"}                        # concrete adapters: only `project` may import them (`audio` declares the ports `media` implements, so `media` imports it)
PURE = {"core", "scene", "fx", "intent", "comic", "timeline"}     # no file, process, network or environment access (code rules 2.4, D-196)
FORBIDDEN_IN_PURE = {"os", "sys", "subprocess", "socket", "shutil", "tempfile", "urllib", "http", "importlib"}


class TestDependencies(unittest.TestCase):
    def edges(self):
        found = set()
        for path, tree in trees():
            for dotted in imports(path, tree):
                target = dotted.split(".")[1]
                if target in MODULES and target != module_of(path):
                    found.add((module_of(path), target, dotted, str(path)))
        return found

    def test_import_direction_has_no_cycle_or_backward_edge(self):
        """VK-43: every import between modules (absolute, `from vidkit import x`, or relative) follows the allowed edges, goes through the
        module root, and the graph has no cycle."""
        edges = self.edges()
        self.assertTrue(edges)
        self.assertEqual([e for e in edges if e[1] not in ALLOWED[e[0]]], [], "edges not allowed by the SAD")
        self.assertEqual([e for e in edges if e[2] != f"vidkit.{e[1]}"], [], "imports must go through the module root (code rules 1c)")
        graph = {m: {e[1] for e in edges if e[0] == m} for m in MODULES}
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
        """VK-44: media and assets are imported only by `project` (the composition root), never by a library module."""
        self.assertEqual([e for e in self.edges() if e[1] in ADAPTERS and e[0] != "project"], [])

    def test_nothing_imports_impl_except_the_module_root(self):
        """Code rules 1c: inside a module only its own `__init__.py` imports `impl`."""
        for path, tree in trees():
            if "impl" in path.parts or (path.name == "__init__.py" and path.parent.name == module_of(path)):
                continue
            own = module_of(path)
            for node in ast.walk(tree):
                if isinstance(node, ast.ImportFrom):
                    parts = (node.module or "").split(".")
                    if node.level > 0 and ("impl" in parts or any(a.name == "impl" for a in node.names)):
                        self.fail(f"{path} imports impl")
                    if node.level == 0 and parts[:3] == ["vidkit", own, "impl"]:
                        self.fail(f"{path} imports its own module's impl by absolute path")

    def test_no_module_level_state_or_instances(self):
        """VK-44, code rules 2.2: no module-level list, dict, set or object created by a call (except `__all__`)."""
        for path, tree in trees():
            for node in tree.body:
                if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
                    self.fail(f"{path}: a call at module level (side effect)")
                if isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value is not None:
                    targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                    names = [t.id for t in targets if isinstance(t, ast.Name)]
                    if "__all__" in names:
                        continue
                    is_typevar = isinstance(node.value, ast.Call) and getattr(node.value.func, "id", "") == "TypeVar"   # a type variable is not state
                    bad = not is_typevar and isinstance(node.value, (ast.List, ast.Dict, ast.Set, ast.ListComp, ast.DictComp, ast.SetComp, ast.Call))
                    self.assertFalse(bad, f"{path}: module-level state or instance {names}")

    def test_pure_modules_do_no_input_or_output(self):
        """VK-44, code rules 2.4: core, scene and fx import no os, sys, subprocess, socket and so on, and never call open() or print()."""
        for path, tree in trees():
            if module_of(path) not in PURE:
                continue
            for node in ast.walk(tree):
                names = []
                if isinstance(node, ast.Import):
                    names = [a.name.split(".")[0] for a in node.names]
                elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                    names = [node.module.split(".")[0]]
                self.assertFalse(set(names) & FORBIDDEN_IN_PURE, f"{path} imports {names}")
                if isinstance(node, ast.Call) and getattr(node.func, "id", "") in {"open", "print", "input"}:
                    self.fail(f"{path} calls {node.func.id}()")

    def test_no_print_outside_project_and_no_wildcard_imports(self):
        """Code rules 5.4: library code never prints and never uses `import *`."""
        for path, tree in trees():
            for node in ast.walk(tree):
                if isinstance(node, ast.ImportFrom):
                    self.assertFalse(any(a.name == "*" for a in node.names), f"{path} uses a wildcard import")
                if module_of(path) != "project" and isinstance(node, ast.Call) and getattr(node.func, "id", "") == "print":
                    self.fail(f"{path} calls print()")
