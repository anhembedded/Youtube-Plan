"""The collaborators of the build, injected by the composition root."""
from __future__ import annotations

from dataclasses import dataclass

from vidkit.audio import TrackWriter
from vidkit.core import Ctx
from vidkit.niche import ImageSource, UseCase
from vidkit.qa import FactsChecker, Linter, MediaProbe
from vidkit.render import Encoder, SceneRenderer

from ..contracts.builders import ManifestWriter

__all__ = ["Dependencies"]


@dataclass(frozen=True)
class Dependencies:
    """Every abstraction the standard builder needs (code rules section 2).

    >>> Dependencies.__dataclass_fields__.keys() >= {"images", "encoder", "ctx"}
    True
    """
    ctx: Ctx
    images: ImageSource
    use_case: UseCase
    linter: Linter
    renderer: SceneRenderer
    encoder: Encoder
    tracks: TrackWriter
    checker: FactsChecker
    probe: MediaProbe
    manifest: ManifestWriter
