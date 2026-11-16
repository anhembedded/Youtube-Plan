"""Runs the four test levels in order and stops at the first failing level (VK-41, VK-45).

Usage (from anywhere): python3 tools/vidkit/run_tests.py
Integration tests need ffmpeg and fail when it is missing; set VIDKIT_SKIP_MEDIA=1 to skip that level on purpose, and the script says so.
Regression goldens depend on libraqm (cloud machine, GOLDEN.md); set VIDKIT_SKIP_REGRESSION=1 on machines without it.
"""
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LEVELS = ("unit", "module", "integration", "regression")


def main() -> int:
    skip_media = os.environ.get("VIDKIT_SKIP_MEDIA") == "1"
    skip_regression = os.environ.get("VIDKIT_SKIP_REGRESSION") == "1"
    for level in LEVELS:
        if level == "integration" and skip_media:
            print("integration: NOT RUN (VIDKIT_SKIP_MEDIA=1); the media level is untested")
            continue
        if level == "regression" and skip_regression:
            print("regression: NOT RUN (VIDKIT_SKIP_REGRESSION=1); the regression level is untested")
            continue
        t0 = time.time()
        run = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", f"tests/{level}", "-t", ".", "-p", "test_*.py"],
                             cwd=ROOT, capture_output=True, text=True)
        ran = re.search(r"Ran (\d+) test", run.stderr)
        print(f"{level}: {ran.group(1) if ran else '0'} tests, {time.time() - t0:.1f} s, {'OK' if run.returncode == 0 else 'FAILED'}")
        if run.returncode != 0:
            print(run.stderr[-3000:])
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
