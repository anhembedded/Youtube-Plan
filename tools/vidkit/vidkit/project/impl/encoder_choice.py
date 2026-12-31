"""The `--encoder` option of the render commands and the encoder it gives (EPIC-014D, D-116)."""
from __future__ import annotations

import argparse

from vidkit.core import SubtitleTrack
from vidkit.media import ENCODER_CHOICES, EncodeProfile, EncoderChooser, FfmpegCommandBuilder, FfmpegEncoder, ProbingEncoderChooser, SegmentedFfmpegEncoder
from vidkit.runtime import Allocation, HostResourceBroker, ResourceBroker
from .runtime import video_render_spec

__all__ = ["add_encoder_argument", "choose_codec", "encoder_for_allocation", "make_encoder"]


def add_encoder_argument(parser: argparse.ArgumentParser) -> None:
    """Adds `--encoder`.

    >>> p = argparse.ArgumentParser(); add_encoder_argument(p); p.parse_args([]).encoder
    'auto'
    """
    parser.add_argument("--encoder", choices=ENCODER_CHOICES, default="auto",
                        help="auto: a hardware H.264 encoder (nvenc, amf, qsv) when one really works on this machine, else the CPU (default); cpu: always the CPU (libx264)")


def choose_codec(args: argparse.Namespace, chooser: EncoderChooser | None = None, reporter=None) -> str:
    """The codec for `args.encoder` (`auto` when the command has no such option): a hardware one that passed a test encode, or `libx264`. Prints which one is used.

    >>> choose_codec(argparse.Namespace(encoder="cpu"))
    encoder: libx264
    'libx264'
    """
    codec = (chooser or ProbingEncoderChooser()).choose(getattr(args, "encoder", "auto"))
    msg = f"encoder: {codec}"
    if reporter is not None:
        reporter.info(msg)
    else:
        print(msg)
    return codec


def encoder_for_allocation(allocation: Allocation, profile: EncodeProfile, codec: str,
                           subtitle: SubtitleTrack | None = None,
                           zones: tuple[tuple[int, int, int, int], ...] = (),
                           reporter=None) -> FfmpegEncoder | SegmentedFfmpegEncoder:
    """Build the encoder dictated by a broker-issued ``Allocation`` (Pit of Success API, EPIC-061).

    >>> type(encoder_for_allocation(Allocation(1, 32 * 2**20, 15.0, False, "low", 300.0), EncodeProfile.sample(), "libx264")).__name__
    'SegmentedFfmpegEncoder'
    """
    if allocation.segment_seconds is not None:
        return SegmentedFfmpegEncoder(allocation.segment_seconds, profile=profile, codec=codec, subtitle=subtitle, zones=zones, reporter=reporter)
    return FfmpegEncoder(profile=profile, builder=FfmpegCommandBuilder(codec, subtitle, zones))


def make_encoder(args: argparse.Namespace, profile: EncodeProfile, chooser: EncoderChooser | None = None, reporter=None,
                 subtitle: SubtitleTrack | None = None, codec: str | None = None,
                 zones: tuple[tuple[int, int, int, int], ...] = (),
                 broker: ResourceBroker | None = None) -> FfmpegEncoder | SegmentedFfmpegEncoder:
    """The encoder for `args.encoder` (see `choose_codec`), or for `codec` when the caller chose it already (then nothing is printed). `zones` are painted over the frame (VK-182).
    Uses `SegmentedFfmpegEncoder` automatically when `ResourceBroker` grants a bounded `segment_seconds` (EPIC-061F).

    >>> make_encoder(argparse.Namespace(encoder="cpu"), EncodeProfile.sample()).executable
    encoder: libx264
    'ffmpeg'
    """
    codec = codec or choose_codec(args, chooser, reporter)
    alloc = (broker or HostResourceBroker()).allocate(video_render_spec())
    if reporter is not None:
        seg = f"{alloc.segment_seconds:g}s" if alloc.segment_seconds is not None else "single"
        reporter.info(f"resource allocation [video_render]: workers={alloc.workers} cache={alloc.cache_bytes // (1024 * 1024)}MiB segment={seg} ({alloc.reason})")
    return encoder_for_allocation(alloc, profile, codec, subtitle, zones, reporter=reporter)
