"""Render adapter factories and acceleration choices for sampler and blender (EPIC-014E, D-116)."""
from __future__ import annotations

import argparse
import math
from dataclasses import replace

from vidkit.core import CvCubicSampler, CvFrameBlender, CvImageWarper, FrameBlender, ImageSampler, ImageWarper, PaddedLanczosSampler, PillowFrameBlender, PillowImageWarper, VidkitError
from vidkit.media import GL_BACKENDS, EncodeProfile

from ..models.render_profile import QUALITIES, MotionSettings, RenderProfile

__all__ = ["ACCEL_CHOICES", "add_acceleration_argument", "add_draft_scale_argument", "add_motion_arguments", "add_quality_argument", "encode_profile", "has_opencv",
           "make_blender", "make_sampler", "motion_settings", "render_profile", "resolve_gl", "scaled_project"]

ACCEL_CHOICES = ("auto", "fast", "pillow")
PREVIEW_SHORT_SIDE = 480    # owner, 2026-11-29 (VK-94): 480p and 10 frames a second are enough for a cut that is not final
PREVIEW_FPS = 10


def add_acceleration_argument(parser: argparse.ArgumentParser) -> None:
    """Adds `--accel`.

    >>> p = argparse.ArgumentParser(); add_acceleration_argument(p); p.parse_args([]).accel
    'auto'
    """
    parser.add_argument("--accel", choices=ACCEL_CHOICES, default="auto",
                        help="auto: accelerated OpenCV sampler and blender if available, else Pillow (default); "
                             "fast: prefer accelerated OpenCV adapters; pillow: pure Pillow adapters")


def has_opencv() -> bool:
    """True when OpenCV (cv2) and numpy are present and functional.

    >>> isinstance(has_opencv(), bool)
    True
    """
    try:
        import cv2  # noqa: F401
        import numpy  # noqa: F401
        return True
    except ImportError:
        return False


def make_sampler(accel: str = "auto", max_cached: int = 16, quality: str = "sample") -> ImageSampler:
    """Returns an ImageSampler: final quality always uses the reference CvCubicSampler (D-146); sample quality follows accel.

    >>> isinstance(make_sampler("pillow"), PaddedLanczosSampler)
    True
    """
    if quality == "final":
        if not has_opencv():
            raise VidkitError(
                "final quality requires OpenCV (cv2) for the reference sampler CvCubicSampler (D-146)",
                fix="install opencv-python and numpy, or use --quality sample",
            )
        return CvCubicSampler(max_cached=max_cached)
    if accel == "pillow":
        return PaddedLanczosSampler(max_cached=max_cached)
    if has_opencv():
        return CvCubicSampler(max_cached=max_cached)
    return PaddedLanczosSampler(max_cached=max_cached)


def make_blender(accel: str = "auto") -> FrameBlender:
    """Returns a FrameBlender according to the requested acceleration mode and environment availability.

    >>> isinstance(make_blender("pillow"), PillowFrameBlender)
    True
    """
    if accel == "pillow":
        return PillowFrameBlender()
    if has_opencv():
        return CvFrameBlender()
    return PillowFrameBlender()


def make_warper(accel: str = "auto", quality: str = "sample") -> ImageWarper:
    """Returns the ImageWarper for a build: OpenCV at `final` quality (owner Q-054, D-205), else by `accel` like the sampler; Pillow when OpenCV is missing or asked for.

    >>> isinstance(make_warper("pillow"), PillowImageWarper)
    True
    """
    if accel == "pillow" and quality != "final":
        return PillowImageWarper()
    return CvImageWarper() if has_opencv() else PillowImageWarper()


def add_draft_scale_argument(parser: argparse.ArgumentParser) -> None:
    """Adds `--draft-scale`.

    >>> p = argparse.ArgumentParser(); add_draft_scale_argument(p); p.parse_args([]).draft_scale
    1.0
    """
    parser.add_argument(
        "--draft-scale",
        type=float,
        default=1.0,
        metavar="SCALE",
        help="scale frame width and height for fast draft renders (0 < SCALE <= 1.0, e.g. 0.5; always rounded to even pixels)",
    )


def _even_dim(value: int) -> int:
    return max(2, (value // 2) * 2)


def _nearest_even(value: float) -> int:
    return max(2, 2 * int(value / 2 + 0.5))


def add_quality_argument(parser: argparse.ArgumentParser) -> None:
    """Adds `--quality`.

    >>> p = argparse.ArgumentParser(); add_quality_argument(p); p.parse_args([]).quality
    'sample'
    """
    parser.add_argument("--quality", choices=QUALITIES, default="sample",
                        help="preview: 480p at 10 fps in files marked _preview, for a quick look; sample: full size draft (default); final: delivery quality, slower and larger")


def add_motion_arguments(parser: argparse.ArgumentParser, trims: bool = True) -> None:
    """Adds `--gl` and, for a command that trims the motion cache, `--motion-cache-gb`.

    >>> p = argparse.ArgumentParser(); add_motion_arguments(p); motion_settings(p.parse_args([])).gl
    'auto'
    """
    parser.add_argument("--gl", choices=("auto", *GL_BACKENDS), default="auto", help="GL backend of the motion renderer; auto: angle for --quality preview on Windows and macOS, null otherwise (VK-96)")
    if trims:
        parser.add_argument("--motion-cache-gb", type=float, default=MotionSettings().cache_gb, metavar="GIB",
                            help="after a full sample or final build, remove old motion sequences until the cache is at most this big; sequences of this build and "
                                 "those used within the last hour are kept (default: %(default)s)")


def motion_settings(args: argparse.Namespace) -> MotionSettings:
    """The motion options of a command line.

    >>> motion_settings(argparse.Namespace()).cache_gb
    20.0
    """
    default = MotionSettings()
    size = getattr(args, "motion_cache_gb", default.cache_gb)
    if not math.isfinite(size) or size < 0:
        raise VidkitError(f"motion-cache-gb must be 0 or more, got {size}", fix="pass e.g. --motion-cache-gb 20")
    return MotionSettings(getattr(args, "gl", default.gl), size)


def resolve_gl(choice: str, platform: str, quality: str = "sample") -> str:
    """The backend `auto` stands for on `platform` (`sys.platform`). Only a preview takes the faster `angle`, because it changes pixels (D-176).

    >>> (resolve_gl("auto", "win32", "preview"), resolve_gl("auto", "win32", "final"), resolve_gl("swangle", "win32", "final"))
    ('angle', 'null', 'swangle')
    """
    if choice != "auto":
        return choice
    return "angle" if quality == "preview" and platform in ("win32", "darwin") else "null"


def render_profile(quality: str, draft_scale: float = 1.0) -> RenderProfile:
    """The one place that turns `--quality` and `--draft-scale` into what a build does (VK-94).

    >>> (render_profile("preview").suffix, render_profile("sample", 0.5).suffix, render_profile("final").suffix)
    ('_preview', '_draft', '')
    """
    if quality not in QUALITIES:
        raise VidkitError(f"unknown quality {quality!r}", fix=f"use one of: {', '.join(QUALITIES)}")
    if not (0.0 < draft_scale <= 1.0):
        raise VidkitError(f"draft-scale must be between 0 (exclusive) and 1.0, got {draft_scale}", fix="pass e.g. --draft-scale 0.5")
    if draft_scale < 1.0 and quality != "sample":
        raise VidkitError(f"draft-scale cannot be combined with --quality {quality}", fix="use --quality sample with --draft-scale, or omit --draft-scale")
    if quality == "preview":
        return RenderProfile(quality, short_side=PREVIEW_SHORT_SIDE, fps=PREVIEW_FPS, suffix="_preview")
    return RenderProfile(quality, scale=draft_scale, suffix="_draft" if draft_scale < 1.0 else "")


def encode_profile(quality: str) -> EncodeProfile:
    """The encoder effort of a quality.

    >>> encode_profile("preview").name
    'preview'
    """
    return {"preview": EncodeProfile.preview, "final": EncodeProfile.final}.get(quality, EncodeProfile.sample)()


def scaled_project(project, draft_scale: float = 1.0, quality: str = "sample"):
    """`project` as the profile of `quality` and `draft_scale` draws it: a smaller frame (even pixels, never larger) and, for preview, a lower frame rate.

    >>> from dataclasses import dataclass
    >>> @dataclass
    ... class _P: width: int; height: int; fps: int = 30
    >>> p = scaled_project(_P(1920, 1080), quality="preview")
    >>> (p.width, p.height, p.fps)
    (854, 480, 10)
    """
    profile = render_profile(quality, draft_scale)
    scale = profile.scale if profile.short_side is None else min(1.0, profile.short_side / min(project.width, project.height))
    changes = {} if profile.fps is None else {"fps": min(profile.fps, project.fps)}
    if scale < 1.0:
        fit = _nearest_even if profile.short_side is not None else lambda v: _even_dim(round(v))    # preview: 853.3 becomes 854; draft: as before
        changes |= {"width": fit(project.width * scale), "height": fit(project.height * scale)}
    return replace(project, **changes) if changes else project
