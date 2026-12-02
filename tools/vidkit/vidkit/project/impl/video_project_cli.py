"""The `video-check` command: is the vidkit project of a video folder complete?"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from vidkit.assets import MarkdownAssetRegister
from vidkit.core import VidkitError
from vidkit.media import ProbingEncoderChooser
from vidkit.qa import Finding

from ..contracts.commands import CheckCommand
from ..models.options import CheckOptions
from .console_reporter import ConsoleReporter
from .environment_probe import NPM_FIX, SystemEnvironmentProbe
from .file_project_checker import FileProjectChecker
from .json_build_manifest import JsonBuildManifest
from .json_niche_pack_loader import JsonNichePackLoader
from .json_project_loader import JsonProjectLoader
from .output_mode import add_json_argument
from .repo_root import find_repo_root
from .subprocess_tool_runner import SubprocessToolRunner
from .system_clock import SystemClock
from ..models.niche_pack import ScriptTemplate

__all__ = ["StandardCheckCommand", "add_video_arguments", "run_video_check"]


def add_video_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-check`.

    >>> p = argparse.ArgumentParser(); add_video_arguments(p); p.parse_args(["some/folder"]).folder.name
    'folder'
    """
    parser.add_argument("folder", type=Path, help="a project folder (holds project.json) or a video folder (its produce/VP-* projects are all checked)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found above the video folder)")
    add_json_argument(parser)


def _repo_root(video: Path) -> Path:
    """Find repo root (kept for backward compatibility, delegates to find_repo_root)."""
    return find_repo_root(video)


def _pack_findings(project, repo: Path) -> list:
    """A project whose niche has no readable pack still gets its other checks, with the template defaults and a finding that says so."""
    try:
        JsonNichePackLoader(repo).load(project.niche)
    except VidkitError as e:
        return [Finding("NICHE-PACK", str(e), project.name, None, severity="error")]
    return []


class StandardCheckCommand(CheckCommand):
    """Check one project, or every project of a video folder (EPIC-016C)."""

    def __init__(
        self,
        project_loader,
        pack_loader,
        clock,
        reporter,
        repo_finder=find_repo_root,
        checker_factory=None,
        manifest_factory=None,
        environment_factory=None,
    ) -> None:
        self._project_loader = project_loader
        self._pack_loader = pack_loader
        self._clock = clock
        self._reporter = reporter
        self._repo_finder = repo_finder
        self._checker_factory = checker_factory or (lambda dropped: FileProjectChecker(MarkdownAssetRegister(dropped=dropped)))
        self._manifest_factory = manifest_factory or (lambda r: JsonBuildManifest(r, self._clock))
        self._environment_factory = environment_factory or (lambda r: SystemEnvironmentProbe(r, SubprocessToolRunner(), ProbingEncoderChooser()))

    def _motion_findings(self, project, repo: Path) -> list:
        """`CHECK-MOTION-DEPS`: the scene file has `motions` but the Remotion part cannot run on this machine (VK-111). The scene file is read as JSON, not built."""
        scenes = Path(project.scenes or Path(project.folder) / "scenes.json")
        try:
            declared = bool(json.loads(scenes.read_text(encoding="utf-8")).get("motions"))
        except (OSError, ValueError, AttributeError):
            return []
        missing = self._environment_factory(repo).motion_ready() if declared else []
        if not missing:
            return []
        return [Finding("CHECK-MOTION-DEPS", "the scene file has `motions` but the Remotion part is not ready: " + "; ".join(missing), project.name, None, severity="error", fix=NPM_FIX)]

    def run(self, options: CheckOptions) -> int:
        """Run video check with typed options."""
        try:
            repo = options.repo or self._repo_finder(options.folder)
            loader = self._project_loader
            folders = [options.folder] if (Path(options.folder) / "project.json").is_file() else loader.find(options.folder)
            if not folders:
                raise VidkitError("no video project found", file=str(options.folder), fix="create produce/VP-nnn_<name>/project.json in the video folder")
            worst = 0
            for folder in folders:
                project = loader.load(folder)
                findings = _pack_findings(project, repo)
                dropped = ScriptTemplate().dropped if findings else self._pack_loader.load(project.niche).script.dropped
                findings = findings + self._checker_factory(dropped).check(project) + self._manifest_factory(repo).check(project) + self._motion_findings(project, repo)
                for f in findings:
                    self._reporter.info(f"{f.severity.upper()} {f.code}: {f.message}")
                    self._reporter.record_finding(f.code, f.severity, f.message, getattr(f, "scene", None), getattr(f, "second", None), getattr(f, "file", None), getattr(f, "fix", None), getattr(f, "pointer", None))
                self._reporter.info(f"{project.id} {project.name}: {'complete' if not findings else str(len(findings)) + ' problem(s)'}")
                worst = max(worst, 1 if any(f.severity == "error" for f in findings) else 0)
            return worst
        except VidkitError as e:
            self._reporter.error(f"ERROR: {e}")
            self._reporter.record_error(str(getattr(e, "message", e)), getattr(e, "file", None), getattr(e, "scene", None), getattr(e, "second", None), getattr(e, "fix", None))
            return 1


def run_video_check(args: argparse.Namespace, reporter=None) -> int:
    """Check one project, or every project of a video (its inputs, its asset register and, when it was built, whether the build manifest still matches the inputs, VK-31); print the findings and return the exit code (0 when all are complete).

    >>> run_video_check.__name__
    'run_video_check'
    """
    from .command_wiring import CommandWiring
    from ..models.options import CheckOptions
    opts = CheckOptions(folder=args.folder, repo=getattr(args, "repo", None))
    return CommandWiring.create(repo_root=opts.repo, reporter=reporter or ConsoleReporter()).check_command().run(opts)
