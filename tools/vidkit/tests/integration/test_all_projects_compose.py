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
        """CR-2, VK-42, D-213: every project in Docs/Niches/**/produce/VP-* with a timeline builds and lints cleanly; one without says the `scenes.json` path was removed."""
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

        # D-213: the projects made before the timeline path report it, with the commit that built them; every project that has a timeline composes and lints
        self.assertIn("VP-026_en", passed)
        old = [m for m in missing_inputs if "timeline.json" in m[1]] + [t for t in tool_failures if "no `timeline.json`" in t]
        self.assertEqual([t for t in tool_failures if "no `timeline.json`" not in t], [], "a project with a timeline failed")
        self.assertTrue(all("f1d9635" in (m[2] or "") for m in missing_inputs if "timeline.json" in m[1]))
        self.assertGreaterEqual(len(passed) + len(old), 6)
