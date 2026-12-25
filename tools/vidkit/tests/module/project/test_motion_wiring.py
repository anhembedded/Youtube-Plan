"""VK-94, VK-95, VK-96: the commands really call the motion phase, name their outputs by the profile and hand the motion options down."""
import argparse
import tempfile
import unittest
from dataclasses import dataclass
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from tests.fakes.doubles import FakeRunEstimator, RecordingReporter
from vidkit.audio import Cue
from vidkit.core import Composition, PillowFrameBlender, SmoothStep
from vidkit.fx import FootageLayer
from vidkit.media import ContentAddressedMotionCache, FallbackMotionCache
from vidkit.render import MonotonicStopwatch
from vidkit.render.impl.memory_layer_profiler import MemoryLayerProfiler
from vidkit.render.impl.timed_layer import TimedLayer
from vidkit.scene import Crossfade, DissolveLayer
from vidkit.project.impl import video_build_cli, video_make_cli, video_scene_cli
from vidkit.project.impl.video_build_cli import StandardBuildCommand, add_build_arguments
from vidkit.project.impl.video_make_cli import add_make_arguments
from vidkit.project.impl.video_scene_cli import StandardSceneCommand
from vidkit.project.models.niche_pack import NichePack
from vidkit.project.models.options import BuildOptions, SceneOptions
from vidkit.project.models.video_build import BuiltVideo
from vidkit.project.models.render_profile import MotionSettings

class FakeSrtWriter:
    def __init__(self, seen):
        self.seen = seen

    def write(self, cues, out, keep_lines=False):
        self.seen.update(srt=out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("srt", encoding="utf-8")


REPO = Path(__file__).resolve().parents[5]


class _Preparer:
    def __init__(self):
        self.calls = []

    def prepare(self, built, max_bytes, windows=None):
        self.calls.append((max_bytes, windows))
        return 0


class TestCommandWiring(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.folder = Path(self._tmp.name)
        self.project = _Project(self.folder)
        self.seen, self.preparer = {}, _Preparer()

    def compose(self, project, _pack, accel="auto", quality="sample", motion=None, reporter=None, **kw):
        built = SimpleNamespace(scene=SimpleNamespace(composition=Composition(project.width, project.height, project.fps, 1.0)), cues=(), seconds=1.0, loudness=None, subtitle_setup=())
        return built, SimpleNamespace(), SimpleNamespace(run=lambda _s: ())

    def fakes(self):
        seen = self.seen
        mixer = SimpleNamespace(mix=lambda c, s, out, l: seen.setdefault("mix", out))
        renderer = SimpleNamespace(render=lambda scene, ctx, enc, snd, out: seen.setdefault("mp4", out))
        facts = SimpleNamespace(width=854, height=480, fps=10.0, frames=10, duration=1.0, video_streams=1, audio_streams=1)
        return mixer, renderer, SimpleNamespace(facts=lambda _p: facts)

    def build(self, quality):
        self.seen.clear()
        mixer, renderer, probe = self.fakes()
        encoder = lambda options, profile, reporter=None, subtitle=None, codec=None, zones=(): self.seen.update(profile=profile.name)
        with patch.object(video_build_cli, "compose_video", self.compose), patch.object(video_build_cli, "make_encoder", encoder), patch.object(video_build_cli, "choose_codec", lambda *a, **k: "libx264"):
            StandardBuildCommand(SimpleNamespace(load=lambda _f: self.project), SimpleNamespace(load=lambda _n: None), RecordingReporter(), renderer, probe, mixer,
                                 SimpleNamespace(read=lambda _p: [Cue(0.0, 0.5, "hi")]), FakeSrtWriter(self.seen), lambda _f: self.folder,
                                 motion_preparer=self.preparer, run_estimator=FakeRunEstimator(),
                                 delivery_checks=SimpleNamespace(rows=lambda *a: [])).run(BuildOptions(self.folder, quality=quality, repo=self.folder, motion=MotionSettings(cache_gb=2.0)))

    def test_video_build_prepares_motion_and_marks_every_preview_file(self):
        """VK-94, VK-95: a preview prepares motion without trimming and writes only `_preview` files; a final trims to the asked size."""
        self.build("preview")
        self.assertEqual([self.seen[k].name for k in ("mix", "srt", "mp4")], ["demo_preview_mix.wav", ".demo_preview.tmp.srt", "demo_preview.mkv"])
        self.assertEqual((self.seen["profile"], self.preparer.calls), ("preview", [(None, None)]))
        self.build("final")
        self.assertEqual((self.seen["mp4"].name, self.seen["profile"], self.preparer.calls[-1]), ("demo.mkv", "final", (2 * 2**30, None)))

    def test_video_scene_prepares_only_the_asked_scenes_and_never_trims(self):
        """VK-94, VK-95: `video-scene` asks for the windows of its scenes and writes `_preview` clips."""
        mixer, renderer, _ = self.fakes()
        cutter = SimpleNamespace(cut=lambda mix, a, b, out: self.seen.setdefault("cut", out))
        encoder = lambda options, profile, reporter=None, subtitle=None: self.seen.update(profile=profile.name, subtitle=subtitle)
        said = RecordingReporter()
        with patch.object(video_scene_cli, "compose_video", self.compose), patch.object(video_scene_cli, "make_encoder", encoder), \
             patch.object(video_scene_cli, "slices_of", return_value=[("SC-2", 10, 5)]), patch.object(video_scene_cli, "SceneSlice", lambda *a: None):
            StandardSceneCommand(SimpleNamespace(load=lambda _f: self.project), SimpleNamespace(load=lambda _n: None), renderer, said,
                                 lambda _f: self.folder, mixer, cutter, motion_preparer=self.preparer, srt_reader=SimpleNamespace(read=lambda _p: [])).run(
                SceneOptions(self.folder, ("SC-2",), quality="preview", repo=self.folder))
        self.assertEqual(self.preparer.calls, [(None, ((1.0, 1.5),))])
        self.assertIsNone(self.seen["subtitle"])                  # no cue in the scene: no track, and it is said (VK-103)
        self.assertIn("no speech in this scene", str(vars(said)))
        self.assertEqual((self.seen["mp4"].name, self.seen["cut"].name, self.seen["profile"]), ("demo_SC-2_preview.mkv", "demo_SC-2_preview.wav", "preview"))

    def test_command_lines_carry_the_motion_options_to_the_build(self):
        """VK-95, VK-96: `--gl` and `--motion-cache-gb` of `video-build` and `video-make` reach the build options."""
        want = MotionSettings("swangle", 3.0)
        flags = ["folder", "--gl", "swangle", "--motion-cache-gb", "3"]
        make = argparse.ArgumentParser()
        add_make_arguments(make)
        self.assertEqual(video_make_cli._options_from_args(make.parse_args(flags)).to_build_options().motion, want)
        build, got = argparse.ArgumentParser(), []
        add_build_arguments(build)
        wiring = SimpleNamespace(build_command=lambda workers: SimpleNamespace(run=lambda o: got.append(o.motion) or 0))
        with patch("vidkit.project.impl.command_wiring.CommandWiring.create", return_value=wiring):
            video_build_cli.run_video_build(build.parse_args(flags))
        self.assertEqual(got, [want])

    def test_a_composed_video_carries_the_cache_its_clips_use(self):
        """VK-95: `compose_video` hands the motion cache to the built video, or the motion phase would silently do nothing."""
        built = BuiltVideo(None, (), Path("v.wav"), 1.0)
        builder = lambda *a, **k: SimpleNamespace(build=lambda project: built)
        project = SimpleNamespace(folder=REPO / "tools" / "vidkit", height=480, images=None, timeline=True)
        with patch.object(video_build_cli, "timeline_builder", builder):
            composed = video_build_cli.compose_video(project, NichePack("N"), quality="final")[0]
        self.assertIsInstance(composed.motion_cache, ContentAddressedMotionCache)

    def test_the_motion_cache_follows_the_quality_and_platform(self):
        """VK-96: a preview on Windows draws with angle and falls back to null; a final draws with null."""
        here = SimpleNamespace(folder=REPO / "tools" / "vidkit")
        with patch.object(video_build_cli.sys, "platform", "win32"):
            preview = video_build_cli._motion_cache(here, MotionSettings(), "preview")
            final = video_build_cli._motion_cache(here, MotionSettings(), "final")
        self.assertIsInstance(preview, FallbackMotionCache)
        self.assertEqual((preview.primary._renderer.render_settings(), preview.fallback._renderer.render_settings()), ({"gl": "angle"}, {"gl": "null"}))
        self.assertIsInstance(final, ContentAddressedMotionCache)
        self.assertEqual(final._renderer.render_settings(), {"gl": "null"})


class TestFootageClipsReachThePreparer(unittest.TestCase):
    def test_footage_layers_and_their_wrappers_report_their_clips(self):
        """VK-95: FX-17, a dissolve and a profiled layer all report the clips they draw from."""
        clips = (object(), object())
        a, b = (FootageLayer(c, None, "S", (0.0, 1.0)) for c in clips)
        both = DissolveLayer(a, b, 0.2, 0.2, Crossfade(PillowFrameBlender()), SmoothStep())
        self.assertEqual(a.footage_clips(), clips[:1])
        self.assertEqual(TimedLayer(both, MonotonicStopwatch(), MemoryLayerProfiler()).footage_clips(), clips)


@dataclass(frozen=True)
class _Project:
    folder: Path
    name: str = "demo"
    niche: str = "n"
    width: int = 854
    height: int = 480
    fps: int = 10
    lang: str = "en"
    speech: bool = True

    @property
    def output(self) -> Path:
        return self.folder / "build"

    @property
    def subtitles(self) -> Path:
        return self.folder / "s.srt"


if __name__ == "__main__":
    unittest.main()
