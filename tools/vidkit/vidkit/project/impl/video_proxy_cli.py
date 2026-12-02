"""The `video-proxy` command: small quick-to-seek copies of footage files (VK-140)."""
from __future__ import annotations

import argparse
from pathlib import Path

from vidkit.core import VidkitError
from vidkit.media import FfmpegProxyMaker, ProxyMaker

from .console_reporter import ConsoleReporter

__all__ = ["add_proxy_arguments", "run_video_proxy"]


def add_proxy_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-proxy`.

    >>> p = argparse.ArgumentParser(); add_proxy_arguments(p); p.parse_args(["a.mp4"]).height
    270
    """
    parser.add_argument("clips", nargs="+", type=Path, help="footage files to make a proxy of")
    parser.add_argument("--height", type=int, default=270, help="height of the proxy in pixels, even (default 270)")
    parser.add_argument("--out", type=Path, default=None, help="folder for the proxies (default: a `proxy` folder next to each clip)")
    parser.add_argument("--json", action="store_true", help="accepted for uniformity; the report lines are the same")


def run_video_proxy(args: argparse.Namespace, reporter=None, maker: ProxyMaker | None = None) -> int:
    """Make `<name>_proxy.mp4` of each clip once, and report how much smaller it is.

    >>> run_video_proxy.__name__
    'run_video_proxy'
    """
    rep, maker = reporter or ConsoleReporter(), maker or FfmpegProxyMaker()
    try:
        for clip in args.clips:
            target = (args.out or clip.parent / "proxy") / f"{clip.stem}_proxy.mp4"
            made = maker.make(clip, target, args.height)
            size = f"{clip.stat().st_size / 1024:.0f} KiB to {target.stat().st_size / 1024:.0f} KiB"
            rep.info(f"{target}: {'made' if made else 'already up to date'}, {size}, {args.height}px high")
            rep.record_output("proxy", target)
        return 0
    except VidkitError as e:
        rep.error(f"ERROR: {e}")
        return 1
