"""The `video-pacing` command: the pauses and breaths of a voice against the marks of the script (VK-65)."""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

from vidkit.audio import CuePacingAnalyst, MarkdownPauseMarkReader, MarkdownScriptVoiceReader, PacingReport, SrtReader
from vidkit.core import VidkitError

from ..contracts.commands import PacingCommand
from ..models.niche_pack import NichePack
from ..models.options import PacingOptions
from ..models.video_project import VideoProject
from .console_reporter import ConsoleReporter
from .json_niche_pack_loader import JsonNichePackLoader
from .json_project_loader import JsonProjectLoader
from .output_mode import add_json_argument
from .repo_root import find_repo_root

__all__ = ["StandardPacingCommand", "add_pacing_arguments", "pacing_report", "print_pacing", "run_video_pacing"]


def add_pacing_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-pacing`.

    >>> p = argparse.ArgumentParser(); add_pacing_arguments(p); p.parse_args(["some/folder"]).folder.name
    'folder'
    """
    parser.add_argument("folder", type=Path, help="a project folder (holds project.json)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found above the folder)")
    add_json_argument(parser)


def pacing_report(project: VideoProject, pack: NichePack) -> PacingReport:
    """The pacing of the voice of a project: the marks of its script, the cues of its subtitles and the rules of the niche's pack.

    >>> pacing_report.__name__
    'pacing_report'
    """
    template = pack.script
    texts = MarkdownScriptVoiceReader(template.heading, template.name_pattern, template.column).read(project.script)
    marks = MarkdownPauseMarkReader(template.heading, template.name_pattern, template.column).read(project.script)
    return CuePacingAnalyst().analyse(texts, marks, SrtReader().read(project.subtitles), pack.pacing)


def print_pacing(report: PacingReport, reporter=None) -> None:
    """The table of each scene and the findings, one per line.

    >>> print_pacing(PacingReport((), ()))
    scene     seconds  breaths  per minute  longest stretch
    PACING: no finding
    """
    out = reporter.info if reporter else print
    out("scene     seconds  breaths  per minute  longest stretch")
    for s in report.stats:
        out(f"{s.scene:<9} {s.seconds:>7.1f}  {s.breaths:>7}  {s.per_minute:>10.1f}  {s.longest_run:>13.1f} s")
    for f in report.findings:
        out(f"FLAG {f.code} {f.scene} {f.second:.1f} s: {f.message}")
        if reporter is not None:
            reporter.record_finding(f.code, "warning", f.message, f.scene, f.second)
    out(f"PACING: {len(report.findings)} finding(s)" if report.findings else "PACING: no finding")


class StandardPacingCommand(PacingCommand):
    """Inspect pacing of the voice against pause marks (EPIC-016C)."""

    def __init__(self, project_loader, pack_loader, reporter, repo_finder=find_repo_root) -> None:
        self._project_loader = project_loader
        self._pack_loader = pack_loader
        self._reporter = reporter
        self._repo_finder = repo_finder

    def run(self, options: PacingOptions) -> int:
        """Inspect pacing and return exit code."""
        try:
            repo = options.repo or self._repo_finder(options.folder)
            project = self._project_loader.load(options.folder)
            report = pacing_report(project, self._pack_loader.load(project.niche))
            print_pacing(report, self._reporter)
            return 1 if report.findings else 0
        except VidkitError as e:
            self._reporter.error(f"ERROR: {e}")
            self._reporter.record_error(str(getattr(e, "message", e)), getattr(e, "file", None), getattr(e, "scene", None), getattr(e, "second", None), getattr(e, "fix", None))
            return 1


def run_video_pacing(args: argparse.Namespace, reporter=None) -> int:
    """Print the pacing of the voice of a project; return 0 when there is no finding, 1 when there are findings or a file cannot be read.

    >>> run_video_pacing.__name__
    'run_video_pacing'
    """
    from .command_wiring import CommandWiring
    from ..models.options import PacingOptions
    opts = PacingOptions(folder=args.folder, repo=getattr(args, "repo", None))
    return CommandWiring.create(repo_root=opts.repo, reporter=reporter or ConsoleReporter()).pacing_command().run(opts)
