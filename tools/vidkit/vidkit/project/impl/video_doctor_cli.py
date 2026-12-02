"""The `video-doctor` command: what this machine lacks for vidkit, before a build fails in the middle (D-191 3.6, VK-111)."""
from __future__ import annotations

import argparse
from pathlib import Path

from vidkit.core import VidkitError
from vidkit.media import ProbingEncoderChooser

from ..contracts.commands import DoctorCommand
from ..contracts.environment import EnvironmentProbe
from ..models.options import DoctorOptions
from .console_reporter import ConsoleReporter
from .environment_probe import SystemEnvironmentProbe
from .json_niche_pack_loader import JsonNichePackLoader
from .json_project_loader import JsonProjectLoader
from .output_mode import add_json_argument
from .repo_root import find_repo_root
from .subprocess_tool_runner import SubprocessToolRunner

__all__ = ["StandardDoctorCommand", "add_doctor_arguments", "run_video_doctor"]


def add_doctor_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-doctor`.

    >>> p = argparse.ArgumentParser(); add_doctor_arguments(p); p.parse_args(["--json"]).json
    True
    """
    parser.add_argument("--project", type=Path, default=None, help="also check the font files of the niche pack of this project folder")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found by walking up from the project folder, else from the current folder)")
    add_json_argument(parser)


class StandardDoctorCommand(DoctorCommand):
    """One row for each thing vidkit needs; exit 1 when a required one is missing, 0 when there are only `PASS` and `INFO` rows (VK-111)."""

    def __init__(self, probe_factory, project_loader, reporter) -> None:
        self._probe_factory, self._project_loader, self._reporter = probe_factory, project_loader, reporter

    def _repo(self, options: DoctorOptions) -> Path | None:
        """The repository root; outside a repository the machine is still checked (a project needs one, so `--project` without it stays an error)."""
        try:
            return find_repo_root(options.project or Path.cwd())
        except VidkitError:
            if options.project:
                raise
            self._reporter.info("no repository found from this folder: the Remotion files are not checked (pass --repo to check them)")
            return None

    def run(self, options: DoctorOptions) -> int:
        """Print and record the rows and return the exit code."""
        try:
            repo = options.repo or self._repo(options)
            project = self._project_loader(repo).load(options.project) if options.project else None
            probe: EnvironmentProbe = self._probe_factory(repo)
            rows = probe.rows(project)
        except VidkitError as e:
            self._reporter.error(f"ERROR: {e}")
            self._reporter.record_error(str(getattr(e, "message", e)), getattr(e, "file", None), None, None, getattr(e, "fix", None))
            return 1
        for row in rows:
            self._reporter.info(f"{row.id} {row.verdict} {row.check}: {row.value}")
            self._reporter.record_row(row.id, row.check, row.value, row.verdict)
        flagged = [row for row in rows if row.verdict == "FLAG"]
        unknown = [row.id for row in rows if row.value.startswith("unknown")]
        tail = f"; not checked: {', '.join(unknown)} (no repository)" if unknown else ""
        self._reporter.info((f"{len(rows)} checks: {len(flagged)} to fix" if flagged else f"{len(rows)} checks: everything checked is here") + tail if unknown or flagged else f"{len(rows)} checks: everything vidkit needs is here")
        return 1 if flagged else 0


def run_video_doctor(args: argparse.Namespace, reporter=None) -> int:
    """Check this machine for vidkit and return 1 when something required is missing.

    >>> run_video_doctor.__name__
    'run_video_doctor'
    """
    def probe(repo: Path) -> EnvironmentProbe:
        return SystemEnvironmentProbe(repo, SubprocessToolRunner(), ProbingEncoderChooser(), None if repo is None else JsonNichePackLoader(repo))
    command = StandardDoctorCommand(probe, JsonProjectLoader, reporter or ConsoleReporter())
    return command.run(DoctorOptions(project=getattr(args, "project", None), repo=getattr(args, "repo", None)))
