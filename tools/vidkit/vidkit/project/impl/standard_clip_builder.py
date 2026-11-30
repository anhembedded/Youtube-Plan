"""The slice of the walking skeleton: scene, lint, render, check, manifest."""
from __future__ import annotations

from pathlib import Path

from vidkit.niche import SingleObjectRequest
from vidkit.qa import CheckFailed, LintFailed

from ..contracts.builders import ClipBuilder
from ..models.build import BuildRequest, BuildResult
from ..models.dependencies import Dependencies

__all__ = ["StandardClipBuilder"]


class StandardClipBuilder(ClipBuilder):
    """Builds `skeleton.mkv` and `vidkit-manifest.json` in the output folder.

    >>> StandardClipBuilder.build.__name__
    'build'
    """

    def __init__(self, deps: Dependencies) -> None:
        self._d = deps

    def build(self, request: BuildRequest) -> BuildResult:
        d, out = self._d, Path(request.out_dir)
        picture = d.images.load(request.image)
        scene = d.use_case.build(SingleObjectRequest(picture, request.caption, request.source, request.composition))
        findings = d.linter.run(scene)
        errors = [f for f in findings if f.severity == "error"]
        if errors:
            raise LintFailed(f"{len(errors)} lint finding(s): " + "; ".join(f"{f.code} {f.message}" for f in errors), scene=scene.name,
                             second=errors[0].second, fix="give every picture a source and a matching source line")
        out.mkdir(parents=True, exist_ok=True)
        silence = d.tracks.silence(out / "silence.wav", request.composition.seconds)
        video = out / "skeleton.mkv"
        d.renderer.render(scene, d.ctx, d.encoder, silence, video)
        facts = d.probe.facts(video)
        found = d.checker.check(video, request.composition)
        d.ctx.reporter.info("check: " + ("OK, the file matches the composition" if not found else "; ".join(f.message for f in found)))
        if any(f.severity == "error" for f in found):
            raise CheckFailed("the rendered file does not match its composition: " + "; ".join(f.message for f in found), file=str(video),
                              fix="check the encoder and the composition")
        manifest = d.manifest.write(out / "vidkit-manifest.json", video, facts)
        return BuildResult(video, manifest, facts, tuple(findings + found))
