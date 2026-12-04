"""VK-94, VK-95, VK-96: the preview profile keeps the delivery build safe; motion is prepared before frames and the cache keeps what the build uses."""
import argparse
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from tests.fakes.doubles import FakeStopwatch, RecordingReporter
from vidkit.core import Composition, Span, VidkitError
from vidkit.project.impl.render_adapters import add_motion_arguments, encode_profile, motion_settings, render_profile, resolve_gl, scaled_project
from vidkit.project.impl.sequential_motion_preparer import SequentialMotionPreparer
from vidkit.project.impl.video_make_cli import StandardMakeCommand
from vidkit.project.models.options import MakeOptions, ReviewResult
from dataclasses import dataclass


@dataclass(frozen=True)
class _Size:
    width: int
    height: int
    fps: int = 30


class TestRenderProfile(unittest.TestCase):
    def test_preview_is_480p_at_10_fps_in_both_orientations_and_never_enlarges(self):
        """VK-94: the short side becomes 480 px (even), the rate 10 fps; a smaller or slower project is not enlarged."""
        for given, want in (((1920, 1080, 30), (854, 480, 10)), ((1080, 1920, 30), (480, 854, 10)), ((320, 240, 8), (320, 240, 8))):
            p = scaled_project(_Size(*given), quality="preview")
            self.assertEqual((p.width, p.height, p.fps), want)
        self.assertEqual(scaled_project(_Size(1920, 1080), quality="final"), _Size(1920, 1080))

    def test_profiles_name_their_files_and_encoders(self):
        """VK-94, VK-32: preview and draft mark their files and are not deliveries; preview cannot be combined with a draft scale."""
        self.assertEqual([render_profile(q).delivers for q in ("preview", "sample", "final")], [False, True, True])
        self.assertEqual(encode_profile("preview").preset, "veryfast")
        for bad in (("preview", 0.5), ("final", 0.5), ("huge", 1.0)):
            with self.assertRaises(VidkitError):
                render_profile(*bad)

    def test_motion_options_resolve_the_gl_backend_by_platform(self):
        """VK-96, D-176: `auto` is angle only for a preview on Windows and macOS, so sample and final pixels do not change; a negative cache size is refused."""
        self.assertEqual([resolve_gl("auto", p, "preview") for p in ("win32", "darwin", "linux")], ["angle", "angle", "null"])
        self.assertEqual([resolve_gl("auto", "win32", q) for q in ("sample", "final")], ["null", "null"])
        parser = argparse.ArgumentParser()
        add_motion_arguments(parser)
        self.assertEqual(motion_settings(parser.parse_args(["--gl", "swangle", "--motion-cache-gb", "5"])).cache_gb, 5.0)
        for bad in ("-1", "inf", "nan"):
            with self.assertRaises(VidkitError):
                motion_settings(parser.parse_args(["--motion-cache-gb", bad]))

    def test_regression_a_preview_or_draft_make_never_rewrites_the_subtitles(self):
        """VK-94: incident of the 2026-11-29 review: `video-make --quality preview` replaced a hand-corrected subtitle file."""
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            subtitles = folder / "s.srt"
            subtitles.write_text("corrected by hand", encoding="utf-8")
            made = []
            command = StandardMakeCommand(
                project_loader=SimpleNamespace(load=lambda _f: _Project(folder, subtitles)),
                pack_loader=SimpleNamespace(load=lambda _n: SimpleNamespace(script=SimpleNamespace(dropped=()))),
                checker_factory=SimpleNamespace(check=lambda _p: []), manifest_factory=SimpleNamespace(NAME="build-manifest.json", check=lambda _p: ["stale"]),
                subtitles_cmd=SimpleNamespace(run=lambda _o: made.append(1) or 0), build_cmd=SimpleNamespace(run=lambda o: 0),
                reviewer=SimpleNamespace(review=lambda o: ReviewResult((), None, None, 0)), reporter=RecordingReporter(), repo_finder=lambda _f: folder)
            for options in (MakeOptions(folder, quality="preview"), MakeOptions(folder, draft_scale=0.5)):
                self.assertEqual(command.run(options), 0)
            self.assertEqual(made, [])

    def test_regression_a_preview_or_draft_make_keeps_the_manifest_of_the_delivery_build(self):
        """VK-94, VK-31: found 2026-11-29 (EPIC-025): `video-make --draft-scale` deleted build-manifest.json of the delivery build in its subtitle step."""
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "build-manifest.json").write_text("{}", encoding="utf-8")
            project = _Project(folder)
            manifest = SimpleNamespace(NAME="build-manifest.json", check=lambda _p: ["stale"], write=lambda *a, **k: self.fail("a preview wrote the manifest"))
            seen = []
            command = StandardMakeCommand(
                project_loader=SimpleNamespace(load=lambda _f: project),
                pack_loader=SimpleNamespace(load=lambda _n: SimpleNamespace(script=SimpleNamespace(dropped=()))),
                checker_factory=SimpleNamespace(check=lambda _p: []), manifest_factory=manifest, subtitles_cmd=SimpleNamespace(run=lambda _o: 0),
                build_cmd=SimpleNamespace(run=lambda o: 0),
                reviewer=SimpleNamespace(review=lambda o: seen.append(o.video.name) or ReviewResult((), None, None, 0)),
                reporter=RecordingReporter(), repo_finder=lambda _f: folder)
            for options in (MakeOptions(folder, quality="preview"), MakeOptions(folder, draft_scale=0.5)):
                self.assertEqual(command.run(options), 0)
                self.assertTrue((folder / "build-manifest.json").exists())
            self.assertEqual(seen, ["demo_preview.mkv", "demo_draft.mkv"])


@dataclass(frozen=True)
class _Project:
    folder: Path
    subtitles: Path = Path("none.srt")
    name: str = "demo"
    niche: str = "n"
    width: int = 1920
    height: int = 1080
    fps: int = 30
    lang: str = "en"
    timeline: bool = False
    speech: bool = True

    @property
    def output(self) -> Path:
        return self.folder / "build"


class _Clip:
    def __init__(self, name, log):
        self.name, self._log = name, log

    def prepare(self):
        self._log.append(self.name)
        return Path(self.name)


class TestMotionPreparer(unittest.TestCase):
    def test_clips_are_prepared_in_order_inside_the_window_and_pinned_when_the_cache_is_trimmed(self):
        """VK-95: only layers shown in the asked windows are rendered, one after another, and the trim keeps them."""
        log, trims = [], []
        layers = [SimpleNamespace(layer=SimpleNamespace(span=Span(0.0, 2.0), footage_clips=lambda c=_Clip(n, log): (c,)), offset=off, scene_name=n)
                  for n, off in (("a", 0), ("b", 20), ("c", 40))]
        scene = SimpleNamespace(composition=Composition(4, 4, 10, 6.0), placed_layers=lambda: layers)
        cache = SimpleNamespace(prune=lambda max_bytes, pinned: trims.append((max_bytes, sorted(p.name for p in pinned))) or 0)
        preparer = SequentialMotionPreparer(RecordingReporter(), FakeStopwatch())
        built = SimpleNamespace(scene=scene, motion_cache=cache)
        self.assertEqual(preparer.prepare(built, 100, ((2.5, 3.0), (4.1, 4.2))), 2)
        self.assertEqual((log, trims), (["b", "c"], [(100, ["b", "c"])]))
        self.assertEqual(preparer.prepare(SimpleNamespace(scene=scene, motion_cache=None), 100), 0)
        self.assertEqual((preparer.prepare(built, None), len(trims)), (3, 1))


if __name__ == "__main__":
    unittest.main()
