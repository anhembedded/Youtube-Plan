"""The `video-next` command: where does a project stand and what is the next step (VK-55)."""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

from vidkit.assets import MarkdownAssetRegister
from vidkit.audio import MarkdownScriptVoiceReader
from vidkit.core import VidkitError

from ..contracts.commands import NextCommand
from ..models.options import NextOptions
from .file_next_step_advisor import FileNextStepAdvisor
from .file_project_checker import FileProjectChecker
from .json_build_manifest import JsonBuildManifest
from .json_niche_pack_loader import JsonNichePackLoader
from .json_project_loader import JsonProjectLoader
from .repo_root import find_repo_root
from .system_clock import SystemClock

__all__ = ["StandardNextCommand", "add_next_arguments", "run_video_next"]


def add_next_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-next`.

    >>> p = argparse.ArgumentParser(); add_next_arguments(p); p.parse_args(["some/folder"]).folder.name
    'folder'
    """
    parser.add_argument("folder", type=Path, help="a project folder (holds project.json) or a video folder (each of its produce/VP-* projects is described)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found above the folder)")


class StandardNextCommand(NextCommand):
    """Where a project stands and the one step to take next (EPIC-016C)."""

    def __init__(
        self,
        project_loader,
        pack_loader,
        clock,
        reporter,
        repo_finder=find_repo_root,
        advisor_factory=None,
    ) -> None:
        self._project_loader = project_loader
        self._pack_loader = pack_loader
        self._clock = clock
        self._reporter = reporter
        self._repo_finder = repo_finder
        self._advisor_factory = advisor_factory or (
            lambda pack, repo, clock: FileNextStepAdvisor(
                FileProjectChecker(MarkdownAssetRegister(dropped=pack.script.dropped)),
                JsonBuildManifest(repo, clock),
                MarkdownScriptVoiceReader(pack.script.heading, pack.script.name_pattern, pack.script.column),
            )
        )

    def run(self, options: NextOptions) -> int:
        """Print stage and next step for projects."""
        try:
            repo = options.repo or self._repo_finder(options.folder)
            loader = self._project_loader
            folders = [options.folder] if (Path(options.folder) / "project.json").is_file() else loader.find(options.folder)
            if not folders:
                raise VidkitError("no video project found", file=str(options.folder), fix="make one with `vidkit video-new <video folder>`")
            for folder in folders:
                project = loader.load(folder)
                pack = self._pack_loader.load(project.niche)
                advisor = self._advisor_factory(pack, repo, self._clock)
                step = advisor.advise(project)
                self._reporter.info(f"{project.id} {project.name}: {step.state}\n  NEXT: {step.message}" + (f"\n  RUN:  {step.command}" if step.command else ""))
            return 0
        except VidkitError as e:
            print(f"ERROR: {e}", file=sys.stderr)
            return 1


def run_video_next(args: argparse.Namespace) -> int:
    """Print, for each project, its stage and the next step with the command to run.

    >>> run_video_next.__name__
    'run_video_next'
    """
    from .command_wiring import CommandWiring
    from ..models.options import NextOptions
    opts = NextOptions(folder=args.folder, repo=getattr(args, "repo", None))
    return CommandWiring.create(repo_root=opts.repo).next_command().run(opts)
