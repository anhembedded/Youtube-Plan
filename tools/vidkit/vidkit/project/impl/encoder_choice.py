"""The `--encoder` option of the render commands and the encoder it gives (EPIC-014D, D-116)."""
from __future__ import annotations

import argparse

from vidkit.core import SubtitleTrack
from vidkit.media import ENCODER_CHOICES, EncodeProfile, EncoderChooser, FfmpegCommandBuilder, FfmpegEncoder, ProbingEncoderChooser

__all__ = ["add_encoder_argument", "make_encoder"]


def add_encoder_argument(parser: argparse.ArgumentParser) -> None:
    """Adds `--encoder`.

    >>> p = argparse.ArgumentParser(); add_encoder_argument(p); p.parse_args([]).encoder
    'auto'
    """
    parser.add_argument("--encoder", choices=ENCODER_CHOICES, default="auto",
                        help="auto: a hardware H.264 encoder (nvenc, amf, qsv) when one really works on this machine, else the CPU (default); cpu: always the CPU (libx264)")


def make_encoder(args: argparse.Namespace, profile: EncodeProfile, chooser: EncoderChooser | None = None, reporter=None,
                 subtitle: SubtitleTrack | None = None) -> FfmpegEncoder:
    """The encoder for `args.encoder` (`auto` when the command has no such option): a hardware one that passed a test encode, or `libx264`. Prints which one is used.

    >>> make_encoder(argparse.Namespace(encoder="cpu"), EncodeProfile.sample()).executable
    encoder: libx264
    'ffmpeg'
    """
    codec = (chooser or ProbingEncoderChooser()).choose(getattr(args, "encoder", "auto"))
    msg = f"encoder: {codec}"
    if reporter is not None:
        reporter.info(msg)
    else:
        print(msg)
    return FfmpegEncoder(profile=profile, builder=FfmpegCommandBuilder(codec, subtitle))
