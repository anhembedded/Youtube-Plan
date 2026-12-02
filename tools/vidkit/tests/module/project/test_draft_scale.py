"""Tests for EPIC-016J: `--draft-scale` option, even dimensions, `_draft` naming, and manifest/video-next isolation."""
from __future__ import annotations

import argparse
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock

from tests.fakes.doubles import FakeRunEstimator
from vidkit.core import VidkitError
from vidkit.project.impl.file_next_step_advisor import FileNextStepAdvisor
from vidkit.project.impl.json_build_manifest import JsonBuildManifest
from vidkit.project.impl.render_adapters import add_draft_scale_argument, scaled_project
from vidkit.project.impl.video_build_cli import add_build_arguments
from vidkit.project.impl.video_make_cli import StandardMakeCommand, add_make_arguments
from vidkit.project.impl.video_scene_cli import add_scene_arguments
from vidkit.project.models.options import MakeOptions, ReviewResult
from vidkit.project.models.video_project import VideoProject
from vidkit.qa import Levels


def _make_project(root: Path, width: int = 1080, height: int = 1920) -> VideoProject:
    proj = root / "proj"
    proj.mkdir(parents=True, exist_ok=True)
    for name in ("script.md", "voice.mp3", "sub.srt", "scenes.json", "project.json"):
        (proj / name).write_text("{}", encoding="utf-8")
    out = proj / "build"
    out.mkdir(exist_ok=True)
    return VideoProject(
        id="VP-TEST",
        name="demo",
        lang="en",
        niche="DEMO",
        folder=proj,
        script=proj / "script.md",
        voice=proj / "voice.mp3",
        subtitles=proj / "sub.srt",
        scenes=proj / "scenes.json",
        music=None,
        width=width,
        height=height,
        fps=30,
        output=out,
        images=proj,
        sounds=proj,
        legacy_segments=None,
    )


class TestDraftScale(unittest.TestCase):
    def test_cli_parsers_accept_draft_scale_defaulting_to_1(self):
        for fn, args in (
            (add_build_arguments, ["folder"]),
            (add_make_arguments, ["folder"]),
            (add_scene_arguments, ["folder", "SC-1"]),
        ):
            parser = argparse.ArgumentParser()
            fn(parser)
            self.assertEqual(parser.parse_args(args).draft_scale, 1.0)
            self.assertEqual(parser.parse_args(args + ["--draft-scale", "0.5"]).draft_scale, 0.5)

    def test_scaled_project_rounds_to_even_dimensions_and_validates(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = _make_project(Path(tmp), width=1081, height=1921)
            s = scaled_project(p, 0.5)
            self.assertEqual((s.width, s.height), (540, 960))
            odd = scaled_project(_make_project(Path(tmp), width=1082, height=6), 0.5)
            self.assertEqual((odd.width, odd.height), (540, 2))
            self.assertEqual(MakeOptions(folder=p.folder, draft_scale=0.5).to_build_options().draft_scale, 0.5)
            self.assertEqual(s.width % 2, 0)
            self.assertEqual(s.height % 2, 0)
            self.assertIs(scaled_project(p, 1.0), p)
            for bad in (0.0, -0.5, 1.5):
                with self.assertRaises(VidkitError):
                    scaled_project(p, bad)
            with self.assertRaises(VidkitError):
                scaled_project(p, 0.5, quality="final")

    def test_make_draft_uses_draft_suffix_skips_manifest_and_keeps_video_next_at_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            vp = _make_project(repo)

            class _Clock:
                def now_iso(self) -> str:
                    return "2026-11-19T00:00:00Z"

            class _NoopChecker:
                def check(self, _p):
                    return []

            class _FakeBuild:
                def run(self, opts):
                    self.seen_opts = opts
                    (vp.output / f"{vp.name}_draft.mp4").write_bytes(b"draft-mp4")
                    return 0

            class _FakeReviewer:
                def review(self, opts):
                    self.seen_opts = opts
                    return ReviewResult(facts=SimpleNamespace(duration=1.0), levels=Levels(-14.0, 7.0, -1.5), rows=(), exit_code=0)

            build_cmd = _FakeBuild()
            reviewer = _FakeReviewer()
            manifest = JsonBuildManifest(repo, _Clock())
            cmd = StandardMakeCommand(
                project_loader=SimpleNamespace(load=lambda _f: vp),
                pack_loader=SimpleNamespace(load=lambda _n: SimpleNamespace(niche_dir=repo, script=SimpleNamespace(dropped=()))),
                checker_factory=lambda _p: _NoopChecker(),
                manifest_factory=lambda _r: manifest,
                build_cmd=build_cmd,
                subtitles_cmd=SimpleNamespace(run=lambda _o: 0),
                reviewer=reviewer,
                reporter=MagicMock(),
                repo_finder=lambda _f: repo,
            )
            code = cmd.run(MakeOptions(folder=vp.folder, draft_scale=0.5, repo=repo))
            self.assertEqual(code, 0)
            self.assertEqual(build_cmd.seen_opts.draft_scale, 0.5)
            self.assertEqual(reviewer.seen_opts.video, vp.output / "demo_draft.mkv")
            self.assertEqual(reviewer.seen_opts.out, vp.output / "sheets_draft")
            self.assertFalse((vp.folder / "build-manifest.json").exists())

            next_step = FileNextStepAdvisor(_NoopChecker(), manifest, MagicMock()).advise(vp)
            self.assertEqual(next_step.state, "build")

    def test_build_and_scene_commands_write_draft_outputs_at_scaled_size(self):
        from unittest.mock import patch
        from vidkit.audio import Cue
        from vidkit.project.impl.video_build_cli import StandardBuildCommand
        from vidkit.project.impl.video_scene_cli import StandardSceneCommand
        from vidkit.project.models.options import BuildOptions, SceneOptions

        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            vp = _make_project(repo, width=1080, height=1920)
            seen = {}

            def _fake_compose(project, _pack, accel="auto", quality="sample", motion=None, reporter=None):
                from vidkit.core import Composition
                seen["size"] = (project.width, project.height)
                comp = Composition(project.width, project.height, 30, 1.0)
                scene = SimpleNamespace(composition=comp)
                built = SimpleNamespace(scene=scene, cues=(), seconds=1.0, loudness=None, subtitle_setup=())
                return built, SimpleNamespace(), SimpleNamespace(run=lambda _s: ())

            class _FakeMixer:
                def mix(self, _cues, _sec, out_wav, _loud):
                    seen["mix"] = out_wav
                    return out_wav

            class _FakeCutter:
                def cut(self, _mix, _s, _d, out_wav):
                    seen["cut"] = out_wav
                    return out_wav

            class _FakeRenderer:
                def render(self, _scene, _ctx, _enc, _snd, out_mp4):
                    seen["mp4"] = out_mp4

            probe = SimpleNamespace(facts=lambda _p: SimpleNamespace(width=540, height=960, fps=30.0, frames=30, duration=1.0, video_streams=1, audio_streams=1))
            with patch("vidkit.project.impl.video_build_cli.compose_video", side_effect=_fake_compose), \
                 patch("vidkit.project.impl.video_build_cli.choose_codec", return_value="libx264"), \
                 patch("vidkit.project.impl.encoder_choice.choose_codec", return_value="libx264"), \
                 patch("vidkit.project.impl.video_scene_cli.compose_video", side_effect=_fake_compose):
                b_code = StandardBuildCommand(
                    project_loader=SimpleNamespace(load=lambda _f: vp),
                    pack_loader=SimpleNamespace(load=lambda _n: SimpleNamespace()),
                    reporter=MagicMock(),
                    renderer=_FakeRenderer(),
                    probe=probe,
                    sound_mixer=_FakeMixer(),
                    srt_reader=SimpleNamespace(read=lambda _p: [Cue(0.0, 0.5, "hi")]),
                    srt_writer=SimpleNamespace(write=lambda _c, out_srt, keep_lines=False: (seen.update(srt=out_srt), out_srt.write_text("srt", encoding="utf-8"))),
                    repo_finder=lambda _f: repo,
                    delivery_checks=SimpleNamespace(rows=lambda *a: []),
                    run_estimator=FakeRunEstimator(),
                ).run(BuildOptions(folder=vp.folder, draft_scale=0.5, repo=repo))
                self.assertEqual(b_code, 0)
                self.assertEqual(seen["size"], (540, 960))
                self.assertEqual(seen["mix"].name, "demo_draft_mix.wav")
                self.assertEqual(seen["srt"].name, ".demo_draft_CC_youtube.tmp.srt")
                self.assertTrue((vp.output / "demo_draft_CC_youtube.srt").is_file())
                self.assertEqual(seen["mp4"].name, "demo_draft.mkv")

                with patch("vidkit.project.impl.video_scene_cli.slices_of", return_value=[("SC-1", 0, 15)]):
                    s_code = StandardSceneCommand(
                        project_loader=SimpleNamespace(load=lambda _f: vp),
                        pack_loader=SimpleNamespace(load=lambda _n: SimpleNamespace()),
                        renderer=_FakeRenderer(),
                        reporter=MagicMock(),
                        repo_finder=lambda _f: repo,
                        sound_mixer=_FakeMixer(),
                        track_cutter=_FakeCutter(),
                        srt_reader=SimpleNamespace(read=lambda _p: []),
                    ).run(SceneOptions(folder=vp.folder, scenes=("SC-1",), draft_scale=0.5, repo=repo))
                self.assertEqual(s_code, 0)
                self.assertEqual(seen["cut"].name, "demo_SC-1_draft.wav")
                self.assertEqual(seen["mp4"].name, "demo_SC-1_draft.mkv")
