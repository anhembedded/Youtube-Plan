"""Integration test for all produce/VP-* projects in the repository (CR-2, VK-42).

Ensures every project in the repo can be composed and linted without rendering.
Projects with full inputs must produce 0 lint errors.
Projects with incomplete production assets must report missing input clearly with file name and fix,
and must never crash with unhandled exceptions.
"""
import unittest
from pathlib import Path

from vidkit.core import VidkitError
from vidkit.project.impl.json_project_loader import JsonProjectLoader
from vidkit.project.impl.video_build_cli import compose_video, load_pack

ROOT = Path(__file__).resolve().parents[4]


class TestAllProjectsCompose(unittest.TestCase):
    def test_all_projects_in_repo_compose_and_lint_or_report_missing_inputs(self):
        """CR-2, VK-42: every project in Docs/Niches/**/produce/VP-* builds and lints cleanly or reports missing inputs."""
        projects = sorted((ROOT / "Docs" / "Niches").glob("**/produce/VP-*"))
        self.assertGreaterEqual(len(projects), 6, "expected at least 6 candidate projects in the repository")

        passed = []
        missing_inputs = []
        tool_failures = []

        for p in projects:
            try:
                project = JsonProjectLoader(ROOT).load(p)
                pack = load_pack(project, ROOT)
                built, ctx, linter = compose_video(project, pack)
                findings = linter.run(built.scene)
                errors = [f for f in findings if f.severity == "error"]
                if errors:
                    tool_failures.append(f"{p.name}: lint error: {'; '.join(e.message for e in errors)}")
                else:
                    passed.append(p.name)
            except VidkitError as e:
                msg = str(e)
                if "not found" in msg.lower() or "missing" in msg.lower() or "no such file" in msg.lower():
                    missing_inputs.append((p.name, str(e), getattr(e, "fix", None)))
                else:
                    tool_failures.append(f"{p.name}: VidkitError: {e}")
            except Exception as e:
                tool_failures.append(f"{p.name}: unexpected {type(e).__name__}: {e}")

        # At least 6 projects must pass fully (VP-001_en, VP-002_vi, VP-003_en, VP-004_vi, VP-006_vi, etc.)
        self.assertGreaterEqual(len(passed), 6, f"passed projects: {passed}")
        self.assertIn("VP-001_en", passed)
        self.assertIn("VP-002_vi", passed)
        self.assertIn("VP-003_en", passed)
        self.assertIn("VP-004_vi", passed)
        self.assertIn("VP-006_vi", passed)

        # Incomplete projects are listed as missing inputs with a fix
        missing_names = [m[0] for m in missing_inputs]
        self.assertIn("VP-005_vi", missing_names)
        for name, msg, fix in missing_inputs:
            self.assertIsNotNone(fix, f"{name} reported missing input without fix: {msg}")

        # 0 tool defects
        self.assertEqual(tool_failures, [], f"tool failures encountered: {tool_failures}")
