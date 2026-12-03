"""Run Vidkit tests separately from the documentation guard (VK-41, VK-45)."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
LEVELS = ("unit", "module", "integration", "regression")
MODULE_LEVELS = LEVELS[:2]
PREFIX = "tools/vidkit/"


def available_modules():
    return {p.name for p in (ROOT / "vidkit").iterdir() if (p / "__init__.py").is_file()}


def git_paths(*args):
    paths = subprocess.check_output(["git", *args, "--", PREFIX], cwd=ROOT.parents[1])
    return os.fsdecode(paths).split("\0")


def changed_paths(base, head):
    # --no-renames gives both old and new paths for a move across modules.
    if head is not None:
        return git_paths("diff", "--name-only", "--no-renames", "-z", base, head)
    committed = git_paths("diff", "--name-only", "--no-renames", "-z", f"{base}...HEAD")
    diff = ("diff", "--name-only", "--no-renames", "-z")
    return (committed + git_paths(*diff, "--cached") + git_paths(*diff)
            + git_paths("ls-files", "--others", "--exclude-standard", "-z"))


def select_modules(paths, modules):
    """Return None for shared code, or the set of directly modified modules."""
    selected = set()
    for path in paths:
        if not path.startswith(PREFIX):
            continue
        parts = path.removeprefix(PREFIX).split("/")
        if parts[0] in {"docs", "README.md"} and path.endswith(".md"):
            continue
        if len(parts) >= 3 and parts[0] == "vidkit" and parts[1] in modules:
            selected.add(parts[1])
        elif len(parts) >= 4 and parts[0] == "tests" and parts[1] in MODULE_LEVELS and parts[2] in modules:
            selected.add(parts[2])
        else:
            return None
    return selected


def test_groups(level, selected):
    directory = ROOT / "tests" / level
    if selected is None and level not in MODULE_LEVELS:
        return [(level, ["discover", "-s", f"tests/{level}", "-t", "."])]
    groups = []
    if selected is None:
        # Keep level-root files and packages in one discovery per group.
        selected = {p.name for p in directory.iterdir() if p.is_dir() and (p / "__init__.py").is_file()}
        groups.extend((f"{level}/{p.stem}", [f"tests.{level}.{p.stem}"])
                      for p in sorted(directory.glob("test_*.py")))
    groups.extend((f"{level}/{module}", ["discover", "-s", f"tests/{level}/{module}", "-t", "."])
                  for module in sorted(selected)
                  if (directory / module / "__init__.py").is_file())
    return groups


def run_group(group):
    label, command = group
    result = subprocess.run([sys.executable, "-m", "unittest", *command],
                            cwd=ROOT, capture_output=True, text=True, errors="replace")
    ran = re.search(r"Ran (\d+) tests?", result.stderr)
    count = int(ran[1]) if ran else 0
    passed = result.returncode == 0 and count > 0
    return label, count, passed, result.stdout + result.stderr


def run_suite(selected, jobs):
    skip_levels = {
        "integration": "VIDKIT_SKIP_MEDIA" if os.environ.get("VIDKIT_SKIP_MEDIA") == "1" else None,
        "regression": "VIDKIT_SKIP_REGRESSION" if os.environ.get("VIDKIT_SKIP_REGRESSION") == "1" else None,
    }
    passed = True
    levels = LEVELS if selected is None else MODULE_LEVELS
    for level in levels:
        skip = skip_levels.get(level)
        if skip:
            print(f"{level}: NOT RUN ({skip}=1)", flush=True)
            continue
        groups = test_groups(level, selected)
        if not groups:
            continue
        print(f"{level}: {len(groups)} groups, up to {min(jobs, len(groups))} workers", flush=True)
        # Media levels run as a single suite to preserve shared fixture use.
        with ThreadPoolExecutor(max_workers=min(jobs, len(groups))) as pool:
            for label, count, ok, output in pool.map(run_group, groups):
                print(f"{label}: {count} tests, {'OK' if ok else 'FAILED'}", flush=True)
                if not ok:
                    print(output, flush=True)
                    passed = False
    return int(not passed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--full", action="store_true", help="run all four test levels (default)")
    modes.add_argument("--module", nargs="+", action="extend", help="run unit and module tests for these Vidkit modules")
    modes.add_argument("--changed", action="store_true", help="select modules from Git changes")
    parser.add_argument("--base", default=None, help="base ref for --changed (default: upstream)")
    parser.add_argument("--head", help="compare committed refs only, for CI")
    parser.add_argument("--jobs", type=int, default=min(os.cpu_count() or 1, 4), help="maximum concurrent test processes")
    args = parser.parse_args()
    if args.jobs < 1 or ((args.base is not None or args.head is not None) and not args.changed):
        parser.error("use a positive --jobs and pass --base/--head only with --changed")
    modules = available_modules()
    selected = set(args.module) if args.module else None
    if args.changed:
        try:
            selected = select_modules(changed_paths(args.base or "@{u}", args.head), modules)
        except subprocess.CalledProcessError:
            print("Git comparison unavailable. Running the full suite.", flush=True)
        else:
            if selected is None:
                print("Shared Vidkit change. Running the full suite.", flush=True)
            elif not selected:
                print("No Vidkit modules changed.", flush=True)
                return 0
    if selected is not None:
        unknown = selected - modules
        if unknown:
            parser.error("unknown module(s): " + ", ".join(sorted(unknown)))
        missing = selected - {module for module in selected if any(
            test_groups(level, {module}) for level in MODULE_LEVELS
        )}
        if missing:
            parser.error("no unit or module test packages for: " + ", ".join(sorted(missing)))
        print("Vidkit modules: " + ", ".join(sorted(selected)), flush=True)
    return run_suite(selected, args.jobs)


if __name__ == "__main__":
    sys.exit(main())
