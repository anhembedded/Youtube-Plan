"""Render adapter factories and acceleration choices for sampler and blender (EPIC-014E, D-116)."""
from __future__ import annotations

import argparse
from dataclasses import replace

from vidkit.core import CvCubicSampler, CvFrameBlender, FrameBlender, ImageSampler, PaddedLanczosSampler, PillowFrameBlender, VidkitError

__all__ = ["ACCEL_CHOICES", "add_acceleration_argument", "add_draft_scale_argument", "has_opencv", "make_blender", "make_sampler", "scaled_project"]

ACCEL_CHOICES = ("auto", "fast", "pillow")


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


def scaled_project(project, draft_scale: float, quality: str = "sample"):
    """Return `project` with frame dimensions scaled by `draft_scale` (even pixels) for fast drafts.

    >>> from dataclasses import dataclass
    >>> @dataclass
    ... class _P: width: int; height: int
    >>> p = scaled_project(_P(1080, 1920), 0.5)
    >>> (p.width, p.height)
    (540, 960)
    """
    if not (0.0 < draft_scale <= 1.0):
        raise VidkitError(f"draft-scale must be between 0 (exclusive) and 1.0, got {draft_scale}", fix="pass e.g. --draft-scale 0.5")
    if draft_scale < 1.0 and quality == "final":
        raise VidkitError("draft-scale cannot be combined with --quality final", fix="use --quality sample with --draft-scale, or omit --draft-scale for final")
    if draft_scale == 1.0:
        return project
    return replace(project, width=_even_dim(round(project.width * draft_scale)), height=_even_dim(round(project.height * draft_scale)))
