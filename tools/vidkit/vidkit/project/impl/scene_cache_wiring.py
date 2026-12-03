"""Wires the cache of rendered scenes into a build: the store, the fingerprinter and the salt that every key carries (VK-147, VK-148, D-205 section 3.1)."""
from __future__ import annotations

import argparse
import importlib
import platform
import subprocess
from pathlib import Path

from vidkit.core import FONT_ROLES, Ctx, VidkitError
from vidkit.media import Ffv1SegmentStore, LocalFileFingerprintReader
from vidkit.render import CachedSceneRenderer, MonotonicStopwatch, RangeFrameSource, SceneRenderer
from vidkit.scene import ReflectiveFingerprinter

from .source_digest import source_digest

__all__ = ["cached_renderer", "positive_gb", "scene_cache_folder", "scene_cache_salt", "with_scene_cache"]

LIBRARIES = ("PIL", "numpy", "cv2")


def positive_gb(text: str) -> float:
    """`--scene-cache-gb` value: a number of GiB above 0 (0 would empty the cache after every build, a negative number meant no limit by accident).

    >>> positive_gb("2.5")
    2.5
    """
    try:
        value = float(text)
    except ValueError:
        value = 0.0
    if not value > 0:
        raise argparse.ArgumentTypeError(f"{text!r} is not a size in GiB above 0; write for example 8")
    return value


def scene_cache_folder(project_folder: Path) -> Path:
    """Where the segments of a project live: inside its `build/` folder, which Git ignores (D-028).

    >>> scene_cache_folder(Path("p")).as_posix()
    'p/build/cache/scenes'
    """
    return Path(project_folder) / "build" / "cache" / "scenes"


def _ffmpeg_version() -> str:
    try:
        out = subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True, timeout=20).stdout
    except (OSError, subprocess.SubprocessError):
        return "no ffmpeg"
    return out.splitlines()[0] if out else "ffmpeg"


def _library_versions() -> str:
    parts = []
    for name in LIBRARIES:
        try:
            parts.append(f"{name} {getattr(importlib.import_module(name), '__version__', 'installed')}")
        except ImportError:
            parts.append(f"{name} none")
    return "; ".join(parts)


def _font_files(ctx: Ctx) -> list[Path]:
    """The font file of every role, so a changed font file changes every key."""
    files = []
    for role in sorted(FONT_ROLES):
        try:
            files.append(Path(ctx.fonts.load_role(role, 20).path))
        except (OSError, VidkitError, AttributeError):
            files.append(Path(role))
    return files


def scene_cache_salt(ctx: Ctx, quality: str, sampler: str, blender: str) -> str:
    """The part of every key that is not in a scene: vidkit, libraries, ffmpeg, quality, the classes that draw, the theme and the font files.

    >>> from vidkit.core import Theme
    >>> scene_cache_salt(Ctx(Theme(), fonts=None, reporter=None, text=None), "final", "S", "B").count("|") >= 5
    True
    """
    from vidkit import __version__
    reader = LocalFileFingerprintReader()
    theme = ReflectiveFingerprinter(file_reader=reader).fingerprint((ctx.theme, [] if ctx.fonts is None else _font_files(ctx)))
    text = type(ctx.text).__name__ if ctx.text is not None else "-"
    warper = type(ctx.warper).__name__ if ctx.warper is not None else "-"
    code = source_digest(Path(__file__).resolve().parents[2])        # the class code of every layer: `__version__` is a constant and says nothing about an edit
    return "|".join((__version__, code, platform.python_version(), _library_versions(), _ffmpeg_version(), quality, f"{sampler}/{blender}/{text}/{warper}", theme))


def cached_renderer(inner: SceneRenderer, folder: Path, salt: str, max_gb: float, verify: bool, stopwatch) -> SceneRenderer:
    """`inner` wrapped in a renderer that reads unchanged scenes from `folder`; `inner` itself when it cannot draw runs of frames.

    >>> from vidkit.render import MonotonicStopwatch
    >>> cached_renderer(object(), Path("x"), "s", 1.0, False, MonotonicStopwatch()).__class__.__name__
    'object'
    """
    if not isinstance(inner, RangeFrameSource):
        return inner
    return CachedSceneRenderer(stopwatch, inner, Ffv1SegmentStore(folder), ReflectiveFingerprinter(file_reader=LocalFileFingerprintReader()), salt, int(max_gb * 2**30), verify)


def with_scene_cache(options, ctx: Ctx, renderer: SceneRenderer, reporter) -> SceneRenderer:
    """`renderer`, wrapped to read unchanged scenes from the scene cache when the build asked for it; `--clear-scene-cache` empties the store first.

    >>> with_scene_cache.__name__
    'with_scene_cache'
    """
    from .render_adapters import make_blender, make_sampler
    asked = options.scene_cache != "off" or options.verify_scene_cache
    folder = scene_cache_folder(options.folder)
    if options.clear_scene_cache:
        reporter.info(f"scene cache: removed {Ffv1SegmentStore(folder).clear() // 2**20} MiB")
    if not asked:
        return renderer
    salt = scene_cache_salt(ctx, options.quality, type(make_sampler(options.accel, quality=options.quality)).__name__, type(make_blender(options.accel)).__name__)
    cached = cached_renderer(renderer, folder, salt, options.scene_cache_gb, options.verify_scene_cache, MonotonicStopwatch())
    if cached is renderer:
        reporter.info("scene cache: asked for, but this renderer cannot draw runs of frames, so the build runs without it")
    return cached
