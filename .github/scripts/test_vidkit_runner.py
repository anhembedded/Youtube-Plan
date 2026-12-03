"""Coverage for VK-41 module selection and full-suite discovery."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "vidkit"))
import run_tests


class TestVidkitSelection(unittest.TestCase):
    def test_module_and_test_paths_select_only_their_modules(self):
        paths = ["tools/vidkit/vidkit/fx/impl/a.py", "tools/vidkit/tests/module/qa/test_rules.py"]
        self.assertEqual(run_tests.select_tests(paths, {"fx", "qa", "core"}), ({"fx", "qa"}, {run_tests.ARCHITECTURE}))

    def test_shared_paths_select_full_suite(self):
        for path in ("run_tests.py", "vidkit/__init__.py", "tests/integration/test_fx.py",
                     "tests/fakes/fake.py", "docs/schema/scenes.schema.json"):
            with self.subTest(path=path):
                self.assertIsNone(run_tests.select_tests(["tools/vidkit/" + path], {"fx"}))

    def test_docs_only_change_skips_vidkit_tests(self):
        self.assertEqual(run_tests.select_tests(["tools/vidkit/docs/README.md", "AGENTS.md"], {"fx"}), (set(), set()))

    def test_tests_only_change_checks_requirement_traceability(self):
        path = "tools/vidkit/tests/module/qa/test_rules.py"
        modules, checks = run_tests.select_tests([path], {"qa"})
        self.assertEqual([label for label, _ in run_tests.test_groups("module", modules, checks)],
                         ["module/qa", "module/architecture/test_traceability"])

    def test_checkable_markdown_schedules_its_contract_tests(self):
        paths = ["tools/vidkit/docs/" + name for name in ("SPEC.md", "fx/KEYS.md", "fx/README.md")]
        modules, checks = run_tests.select_tests(paths, {"fx", "project"})
        self.assertEqual(modules, set())
        self.assertEqual(run_tests.test_groups("unit", modules, checks), [])
        self.assertEqual([label for label, _ in run_tests.test_groups("module", modules, checks)], [
            "module/architecture/test_traceability", "module/fx/test_effect_index",
            "module/project/test_fx_names_table", "module/project/test_scene_schema",
        ])

    def test_source_change_schedules_architecture_once(self):
        paths = ["tools/vidkit/vidkit/qa/__init__.py", "tools/vidkit/docs/SPEC.md"]
        modules, checks = run_tests.select_tests(paths, {"qa"})
        self.assertEqual([label for label, _ in run_tests.test_groups("module", modules, checks)],
                         ["module/architecture", "module/qa"])

    def test_committed_range_and_local_changes(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            def git(*args):
                return subprocess.check_output(["git", *args], cwd=repo, stderr=subprocess.PIPE).decode().strip()

            git("init", "-q")
            git("config", "user.name", "Test")
            git("config", "user.email", "test@example.invalid")
            original = repo / "tools/vidkit/vidkit/fx/old.py"
            original.parent.mkdir(parents=True)
            original.write_text("# original")
            git("add", ".")
            git("commit", "-qm", "initial")
            base = git("rev-parse", "HEAD")
            moved = original.parent.parent / "qa" / "new.py"
            moved.parent.mkdir()
            original.rename(moved)
            git("add", "-A")
            git("commit", "-qm", "move")
            local_head = git("rev-parse", "HEAD")
            git("checkout", "--detach", base)
            upstream_file = original.parent.parent / "media" / "upstream.py"
            upstream_file.parent.mkdir()
            upstream_file.write_text("# changed only upstream")
            git("add", ".")
            git("commit", "-qm", "upstream")
            upstream = git("rev-parse", "HEAD")
            git("checkout", "--detach", local_head)
            staged = original.parent.parent / "render" / "staged.py"
            staged.parent.mkdir()
            staged.write_text("# staged then removed from working tree")
            git("add", str(staged))
            staged.unlink()
            extra = original.parent.parent / "core" / "new file.py"
            extra.parent.mkdir()
            extra.write_text("# untracked")
            with patch.object(run_tests, "ROOT", repo / "tools" / "vidkit"):
                modules = {"fx", "qa", "core", "media", "render"}
                self.assertEqual(run_tests.select_tests(run_tests.changed_paths(base, "HEAD"), modules), ({"fx", "qa"}, {run_tests.ARCHITECTURE}))
                self.assertEqual(run_tests.select_tests(run_tests.changed_paths(upstream, None), modules),
                                 ({"fx", "qa", "core", "render"}, {run_tests.ARCHITECTURE}))

    def test_module_groups_omit_unrelated_and_cross_module_suites(self):
        self.assertTrue(run_tests.test_groups("module", {"qa"}))
        self.assertEqual([label for label, _ in run_tests.test_groups("module", {"qa"})], ["module/qa"])
        self.assertTrue(run_tests.test_groups("integration", None))
        self.assertTrue(run_tests.test_groups("regression", None))


if __name__ == "__main__":
    unittest.main()
