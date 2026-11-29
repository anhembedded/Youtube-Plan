"""The `video-describe` command: print key docs or regenerate JSON Schemas and `KEYS.md` (D-178, VK-98)."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from vidkit.core import VidkitError

from ..contracts.commands import DescribeCommand
from ..models.options import DescribeOptions
from .console_reporter import ConsoleReporter
from .output_mode import add_json_argument
from .repo_root import find_repo_root
from .scene_schema import describe_markdown, describe_text, scene_file_schema, scene_schema

__all__ = ["StandardDescribeCommand", "add_describe_arguments", "run_video_describe"]


def add_describe_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-describe`.

    >>> p = argparse.ArgumentParser(); add_describe_arguments(p); p.parse_args(["FX-01"]).target
    'FX-01'
    """
    parser.add_argument("target", nargs="?", default=None, help="section name (`top`, `scene`, `layer`, ...) or effect code (`FX-01`, ...)")
    parser.add_argument("--all", dest="all_keys", action="store_true", help="describe all sections and effects")
    parser.add_argument("--markdown", action="store_true", help="output key reference in Markdown format")
    parser.add_argument("--write-docs", action="store_true", help="regenerate `tools/vidkit/docs/schema/*.schema.json` and `tools/vidkit/docs/fx/KEYS.md`")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found by walking up)")
    add_json_argument(parser)


def _write_generated_docs(repo: Path, reporter) -> None:
    schema_dir = repo / "tools" / "vidkit" / "docs" / "schema"
    schema_dir.mkdir(parents=True, exist_ok=True)
    scenes_path = schema_dir / "scenes.schema.json"
    scene_path = schema_dir / "scene.schema.json"
    keys_path = repo / "tools" / "vidkit" / "docs" / "fx" / "KEYS.md"
    keys_path.parent.mkdir(parents=True, exist_ok=True)
    scenes_path.write_text(json.dumps(scene_file_schema(), indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    scene_path.write_text(json.dumps(scene_schema(), indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    keys_path.write_text(describe_markdown(), encoding="utf-8", newline="\n")
    for p in (scenes_path, scene_path, keys_path):
        reporter.info(f"wrote {p}")
        reporter.record_output("docs", p)


class StandardDescribeCommand(DescribeCommand):
    """Describe `scenes.json` keys or regenerate schemas and `KEYS.md` (D-178)."""

    def __init__(self, reporter, repo_finder=find_repo_root) -> None:
        self._reporter = reporter
        self._repo_finder = repo_finder

    def run(self, options: DescribeOptions) -> int:
        """Print key description or regenerate schema/markdown docs and return exit code."""
        try:
            if options.write_docs:
                repo = options.repo or self._repo_finder(Path.cwd())
                if repo is None:
                    raise VidkitError("repository root not found", fix="pass --repo <path>")
                _write_generated_docs(repo, self._reporter)
                return 0
            if options.markdown:
                md = describe_markdown()
                self._reporter.info(md)
                self._reporter.record_row("markdown", "describe", str(len(md.splitlines())), "pass")
                return 0
            target = None if options.all_keys else options.target
            text, data = describe_text(target, all_keys=options.all_keys)
            self._reporter.info(text)
            self._reporter.record_row("all" if options.all_keys else (target or "index"), "describe", str(len(data)), "pass")
            return 0
        except (VidkitError, OSError) as e:
            self._reporter.error(f"ERROR: {e}")
            self._reporter.record_error(str(getattr(e, "message", e)), getattr(e, "file", None), getattr(e, "scene", None), getattr(e, "second", None), getattr(e, "fix", None))
            return 1


def run_video_describe(args: argparse.Namespace, reporter=None) -> int:
    """Describe `scenes.json` keys or regenerate schemas and `KEYS.md` (D-178, VK-98).

    >>> run_video_describe.__name__
    'run_video_describe'
    """
    active = reporter or ConsoleReporter()
    opts = DescribeOptions(target=args.target, all_keys=args.all_keys, markdown=args.markdown, write_docs=args.write_docs, repo=args.repo)
    return StandardDescribeCommand(active).run(opts)
