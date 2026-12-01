"""Module tests for the `--estimate-only` path and the history file of `video-build` (D-191 3.7, 3.10; VK-112; EPIC-034K review F-01, F-03, F-04)."""
from __future__ import annotations

import tempfile
import unittest
from dataclasses import dataclass
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from tests.fakes.doubles import FakeStopwatch, RecordingReporter
from vidkit.audio import Cue
from vidkit.core import Composition
from vidkit.project import JsonlRunHistory, StandardRunEstimator
from vidkit.project.impl import video_build_cli
from vidkit.project.impl.video_build_cli import StandardBuildCommand
from vidkit.project.models.options import BuildOptions


@dataclass
class _Project:
    folder: Path
    name: str = "demo"
    niche: str = "n"
    width: int = 90
    height: int = 160
    fps: int = 10
    lang: str = "en"
    speech: bool = True

    @property
    def output(self) -> Path:
        return self.folder / "build"

    @property
    def subtitles(self) -> Path:
        return self.folder / "subtitles.srt"


class _Motion:
    """A layer with footage over the first second of a two-second scene: drawing it would start a motion render."""
    span = (0.0, 1.0)

    def footage_clips(self):
        return ["clip"]


class _Renderer:
    def __init__(self):
        self.drawn = []

    def frame(self, scene, i, ctx):
        self.drawn.append(i)


class _Preparer:
    def __init__(self):
        self.calls = 0

    def prepare(self, *args):
        self.calls += 1
        return 0


class TestEstimateOnly(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.folder = Path(self._tmp.name)
        self.project, self.renderer, self.preparer, self.reporter = _Project(self.folder), _Renderer(), _Preparer(), RecordingReporter()

    def compose(self, project, _pack, **_kw):
        scene = SimpleNamespace(composition=Composition(90, 160, 10, 2.0), placed_layers=lambda: (SimpleNamespace(offset=0, layer=_Motion()),))
        built = SimpleNamespace(scene=scene, cues=(), seconds=2.0, loudness=None, subtitle_setup=())
        return built, SimpleNamespace(), SimpleNamespace(run=lambda _s: ())

    def command(self, history=None):
        return StandardBuildCommand(SimpleNamespace(load=lambda _f: self.project), SimpleNamespace(load=lambda _n: None), self.reporter, self.renderer, SimpleNamespace(),
                                    SimpleNamespace(mix=lambda *a: self.fail("an estimate mixes no sound")), SimpleNamespace(read=lambda _p: [Cue(0.0, 0.5, "hi")]), SimpleNamespace(),
                                    lambda _f: self.folder, motion_preparer=self.preparer, run_estimator=StandardRunEstimator(FakeStopwatch()),
                                    history_factory=history)

    def run_build(self, **options):
        with patch.object(video_build_cli, "compose_video", self.compose), patch.object(video_build_cli, "choose_codec", lambda *a, **k: "libx264"):
            return self.command().run(BuildOptions(self.folder, repo=self.folder, **options))

    def test_vk112_estimate_only_with_motions_prepares_nothing_and_writes_no_file(self):
        """VK-112 (D-191 3.10): a project with a motion layer: exit 0, `prepare` never called, nothing under the project folder, and the frames drawn for the sample are outside the motion layer."""
        before = sorted(self.folder.rglob("*"))
        self.assertEqual(self.run_build(estimate_only=True), 0)
        self.assertEqual((self.preparer.calls, sorted(self.folder.rglob("*"))), (0, before))
        self.assertTrue(self.renderer.drawn and min(self.renderer.drawn) >= 10, self.renderer.drawn)
        self.assertTrue(any(line.startswith("estimate: about") for line in self.reporter.infos))

    def test_vk112_a_history_file_with_bad_utf8_never_stops_the_estimate(self):
        """VK-112 (review F-03): bytes that are not UTF-8 in `run-times.jsonl` are skipped like a half-written line; the entry before and after them is still found."""
        path = self.folder / "run-times.jsonl"
        good = b'{"quality": "sample", "encoder": "libx264", "size": "90x160", "frames": 20}\n'
        path.write_bytes(good + b'{"quality": "sample", "enc\xe1\xbb\n' + b'{"quality": "other"}\n')
        self.assertEqual(JsonlRunHistory(path).latest("sample", "libx264", "90x160")["frames"], 20)


if __name__ == "__main__":
    unittest.main()
