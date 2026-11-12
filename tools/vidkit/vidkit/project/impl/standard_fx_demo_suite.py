"""Renders the effect demos with their sounds."""
from __future__ import annotations

from pathlib import Path

from vidkit.core import Ctx, SoundMixer
from vidkit.render import Encoder, SceneRenderer

from ..contracts.fx_demos import FxDemoSpecs, FxDemoSuite

__all__ = ["StandardFxDemoSuite"]


class StandardFxDemoSuite(FxDemoSuite):
    """For each demo: mix the sounds to the scene's length, render the frames and encode them with that audio into `<FX-nn>_<slug>.mp4`.

    >>> StandardFxDemoSuite.build.__name__
    'build'
    """

    def __init__(self, specs: FxDemoSpecs, ctx: Ctx, renderer: SceneRenderer, encoder: Encoder, mixer: SoundMixer) -> None:
        self._specs, self._ctx, self._renderer, self._encoder, self._mixer = specs, ctx, renderer, encoder, mixer

    def build(self, images: Path, sounds: Path, out: Path) -> list[Path]:
        out = Path(out)
        out.mkdir(parents=True, exist_ok=True)
        clips = []
        for demo in self._specs.demos(images, sounds):
            slug = demo.title.lower().replace(" ", "-")
            track = self._mixer.mix(demo.cues, demo.scene.composition.seconds, out / f"{demo.fx_id}_{slug}.wav")
            clip = out / f"{demo.fx_id}_{slug}.mp4"
            self._ctx.reporter.info(f"{demo.fx_id} {demo.title}: {demo.note}")
            self._renderer.render(demo.scene, self._ctx, self._encoder, track, clip)
            track.unlink(missing_ok=True)
            clips.append(clip)
        return clips
