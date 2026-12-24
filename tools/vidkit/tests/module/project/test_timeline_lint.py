"""VK-178: the timeline lint end to end through its real parts: the parser and the resolver of `timeline`, the view builder, the rules, the pack keys and the build wiring."""
from __future__ import annotations

import json
import tempfile
import unittest
from dataclasses import dataclass, replace
from unittest.mock import patch
from pathlib import Path
from types import SimpleNamespace

from tests.fakes.timeline import FakeKeyCatalogue, parse, timeline
from tests.fakes.doubles import RecordingReporter
from vidkit.assets import AssetRecord, AssetRegister
from vidkit.core import VidkitError
from vidkit.project import JsonNichePackLoader, NichePack, RegisterOriginResolver, StandardTimelineLinter, StandardTimelineViewBuilder, TimelineLinter
from vidkit.project.impl import timeline_video_builder, video_build_cli
from vidkit.project.impl.timeline_video_builder import TimelineVideoBuilder
from vidkit.project.models.options import BuildOptions
from vidkit.project.impl.timeline_lint_rules import timeline_rules
from vidkit.project.models.niche_pack import LintSettings
from vidkit.project.models.video_build import BuiltVideo
from vidkit.qa import Finding
from vidkit.timeline import GraphEditResolver


def footage(cid: str, plate: str, seconds: float, transition=None) -> dict:
    clip = {"id": cid, "duration": seconds, "layer": {"fx": "footage-clip", "clip": plate}}
    return {**clip, "transition": transition} if transition else clip


def built_plan(data: dict, sizes=None):
    spec = parse(data)
    return spec, GraphEditResolver().resolve(spec, {}), dict(sizes or {})


class FakeRegister(AssetRegister):
    def __init__(self, rows: dict[str, str]) -> None:
        self.rows, self.reads = rows, 0

    def read(self, script):
        self.reads += 1
        return [AssetRecord(k, (), v, "PD") for k, v in self.rows.items()]

    def check(self, records, root):
        return []


def linter(rows=None):
    reg = FakeRegister(rows or {})
    return StandardTimelineLinter(StandardTimelineViewBuilder(), lambda pack: reg), reg


def project(register=Path("asset-register.md"), size=(1080, 1920)):
    return SimpleNamespace(register=register, script=Path("timeline.json"), width=size[0], height=size[1])


class TestViewBuilder(unittest.TestCase):
    """VK-178 (ViewBuilder)."""

    def build(self, data, sizes=None, rows=None, frame=(1080, 1920)):
        spec, placed, sz = built_plan(data, sizes)
        return StandardTimelineViewBuilder().build(spec, placed, sz, frame, "t.json", RegisterOriginResolver(rows or {}))

    def test_vk178_the_view_reads_plates_origins_seconds_and_pointers(self):
        data = {**timeline([footage("A", "PL-1", 3.0), footage("B", "PL-2", 2.0, {"fx": "FX-11", "seconds": 0.35})]), "clips": {"PL-1": "plates/PL-1_vf02.mp4", "PL-2": "plates/PL-2.mp4"}}
        view = self.build(data, rows={"PL-2": "VA-09 photo"})
        self.assertEqual([(s.clip, s.plate, s.origin, s.start, s.end) for s in view.pictures], [("A", "PL-1", "VF-02", 0.0, 3.0), ("B", "PL-2", "VA-09", 3.0, 5.0)])
        self.assertEqual([(j.clip, j.fx, j.seconds) for j in view.joins], [("B", "FX-11", 0.35)])
        self.assertTrue(view.pictures[0].pointer.endswith("/clips/0"))
        self.assertTrue(view.portrait)

    def test_vk178_a_named_effect_and_its_code_are_the_same_kind_of_join(self):
        data = {**timeline([footage("A", "PL-1", 1.0), footage("B", "PL-1", 1.0, {"fx": "crossfade", "seconds": 0.3}), footage("C", "PL-1", 1.0, {"fx": "FX-11", "seconds": 0.3})]), "clips": {"PL-1": "x.mp4"}}
        names = {j.fx for j in self.build(data).joins}
        self.assertEqual(len(names), 1, names)

    def test_vk178_a_clip_with_no_plate_is_left_out(self):
        self.assertEqual(self.build(timeline([{"id": "A", "duration": 2.0, "layer": {"fx": "FX-22"}}])).pictures, ())

    def test_vk178_a_picture_clip_has_its_zoom_and_crop_loss(self):
        clip = {"id": "A", "duration": 3.0, "picture": "P1", "frame": {"zoom": 1.1}, "move": {"zoom": 1.3}}
        data = {**timeline([clip]), "pictures": {"P1": {"file": "p1_VA-03.jpg"}}}
        s = self.build(data, sizes={"P1": (2000, 1000)}).pictures[0]
        self.assertEqual((s.zoom_start, s.zoom_end, s.origin), (1.1, 1.3, "VA-03"))
        self.assertAlmostEqual(s.crop_loss, 1 - (1080 / 1920) / 2.0)

    def test_vk178_a_matching_picture_loses_nothing_and_a_footage_clip_has_no_camera(self):
        clip = {"id": "A", "duration": 3.0, "picture": "P1"}
        data = {**timeline([clip, footage("B", "PL-1", 1.0)]), "pictures": {"P1": {"file": "p1.jpg"}}, "clips": {"PL-1": "x.mp4"}}
        a, b = self.build(data, sizes={"P1": (1080, 1920)}).pictures
        self.assertEqual((a.crop_loss, a.zoom_start, a.zoom_end), (0.0, 1.0, 1.0))
        self.assertEqual((b.crop_loss, b.zoom_start, b.zoom_end), (None, None, None))

    def test_vk178_the_overlay_keeps_the_effect_defaults_for_keys_it_does_not_write(self):
        over = [{"id": "o1", "start": 0.0, "end": 1.0, "layer": {"fx": "micro-push", "picture": "PL-5", "dz": 0.0, "transparent": True}},
                {"id": "o2", "start": 0.0, "end": 1.0, "layer": {"fx": "FX-01", "picture": "PL-6"}},
                {"id": "o3", "start": 0.0, "end": 1.0, "layer": {"fx": "FX-22"}}]
        view = self.build(timeline([footage("A", "PL-1", 2.0)], **{"over": ("overlay", over)}), rows={})
        self.assertEqual([(o.clip, o.dz, o.transparent) for o in view.overlays], [("o1", 0.0, True), ("o2", 0.03, False)])

    def test_vk178_the_bed_keeps_its_declared_level(self):
        bed = [{"id": "b", "sound": "BGM-1", "start": 0.0, "end": 2.0, "below_voice_db": 9.0}]
        view = self.build(timeline([footage("A", "PL-1", 2.0)], **{"score": ("bgm", bed)}))
        self.assertEqual([(b.clip, b.below_voice_db) for b in view.beds], [("b", 9.0)])


class TestLinter(unittest.TestCase):
    """VK-178 (Linter)."""

    def pack(self, **lint) -> NichePack:
        return NichePack("t", lint=LintSettings(**lint))

    def long_hold(self):
        return {**timeline([footage("A", "PL-1", 9.0)]), "clips": {"PL-1": "plates/PL-1.mp4"}}

    def built(self, data, **kw):
        return BuiltVideo(None, (), Path("v.mp3"), 9.0, plan=built_plan(data), **kw)

    def test_vk178_a_pack_with_no_limit_runs_nothing_and_reads_nothing(self):
        lint, reg = linter({"PL-1": "VA-01"})
        self.assertEqual(lint.findings(self.built(self.long_hold()), project(), self.pack()), [])
        self.assertEqual(reg.reads, 0)

    def test_vk178_a_long_hold_is_a_warning_through_the_whole_chain(self):
        lint, reg = linter({"PL-1": "VA-01 photo"})
        found = lint.findings(self.built(self.long_hold()), project(), self.pack(dwell_seconds=7.0))
        self.assertEqual([(f.code, f.severity) for f in found], [("LINT-DWELL", "warning")])
        self.assertEqual(reg.reads, 1)

    def test_vk178_bp08_level_error_raises_the_severity(self):
        lint, _ = linter({"PL-1": "VA-01"})
        found = lint.findings(self.built(self.long_hold()), project(), self.pack(dwell_seconds=7.0, bp08_level="error"))
        self.assertEqual([f.severity for f in found], ["error"])

    def test_vk178_a_build_without_a_plan_gives_no_finding(self):
        lint, _ = linter()
        self.assertEqual(lint.findings(BuiltVideo(None, (), Path("v.mp3"), 1.0), project(), self.pack(dwell_seconds=7.0)), [])

    def test_vk178_a_project_without_a_register_still_reads_the_file_names(self):
        lint, reg = linter()
        data = {**timeline([footage("A", "PL-1", 9.0)]), "clips": {"PL-1": "plates/PL-1_va05.jpg"}}
        found = lint.findings(self.built(data), project(register=None), self.pack(dwell_seconds=7.0))
        self.assertEqual((len(found), reg.reads), (1, 0))

    def test_vk178_every_limit_switches_its_own_rule_on(self):
        full = LintSettings(dwell_seconds=7.0, crop_zoom_warn=1.05, crop_zoom_error=1.12, overlay_static=True, zoom_in_share=0.45, join_mix=True, bed_db_range=(8.0, 15.0))
        self.assertEqual([r.code for r in timeline_rules(full)], ["LINT-DWELL", "LINT-DOUBLE-CROP", "LINT-TEXT-MOTION", "LINT-CAMERA-MIX", "LINT-JOIN-MIX", "LINT-BED-DB"])
        self.assertEqual(timeline_rules(replace(full, crop_zoom_warn=None, crop_zoom_error=None))[1].code, "LINT-TEXT-MOTION")


class TestPackKeys(unittest.TestCase):
    """VK-178 (PackKeys)."""

    def load(self, lint: dict):
        with tempfile.TemporaryDirectory() as d:
            niche = Path(d) / "Docs" / "Niches" / "AMN-1_t"
            niche.mkdir(parents=True)
            (niche / "pack.json").write_text(json.dumps({"schema": 1, "name": "AMN-1", "lint": lint}), encoding="utf-8")
            return JsonNichePackLoader(Path(d)).load("AMN-1").lint

    def test_vk178_good_keys_are_read(self):
        lint = self.load({"dwell_seconds": 7.0, "crop_zoom_warn": 1.05, "crop_zoom_error": 1.12, "bed_db_range": [8, 15], "bp08_level": "error", "join_mix": True})
        self.assertEqual((lint.dwell_seconds, lint.bed_db_range, lint.bp08_level, lint.join_mix), (7.0, (8, 15), "error", True))

    def test_vk178_keys_that_cannot_work_are_refused_with_the_key_named(self):
        bad = ({"dwell_seconds": 0}, {"crop_zoom_warn": 1.2}, {"crop_zoom_warn": 1.2, "crop_zoom_error": 1.1}, {"zoom_in_share": 1.0}, {"bed_db_range": [15, 8]}, {"bp08_level": "info"}, {"crop_loss_min": 1.0})
        for lint in bad:
            with self.subTest(lint=lint), self.assertRaises(VidkitError) as caught:
                self.load(lint)
            self.assertIn("lint.", str(caught.exception))
            self.assertTrue(caught.exception.fix)

    def test_vk178_the_amn13_pack_loads_and_switches_all_six_rules_on(self):
        repo = Path(__file__).resolve().parents[5]
        pack = JsonNichePackLoader(repo).load("AMN-13")
        self.assertEqual(len(timeline_rules(pack.lint)), 6)
        self.assertEqual((pack.bed_below_db, pack.bed_default_db), ((-10.0, 26.0), 6.0))


@dataclass(frozen=True)
class _Project:
    script: Path = Path("timeline.json")
    voice: Path = Path("v.wav")
    subtitles: Path = Path("s.srt")
    images: Path = Path(".")
    name: str = "demo"
    niche: str = "n"
    width: int = 1080
    height: int = 1920
    fps: int = 30
    folder: Path = Path(".")
    register: Path | None = None

    @property
    def output(self) -> Path:
        return self.folder / "build"


@dataclass(frozen=True)
class _Spec:
    voice_mean_db: float | None = -20.0
    scenes: tuple = ()


class TestBuildKeepsThePlan(unittest.TestCase):
    """VK-178: the timeline build hands the analysis it made to the lint, and analyses once."""

    def test_vk178_built_video_carries_the_plan_and_analyse_runs_once(self):
        data = {**timeline([footage("A", "PL-1", 2.0)]), "clips": {"PL-1": "x.mp4"}}
        plan, calls = built_plan(data), []
        analyst = SimpleNamespace(analyse=lambda project: calls.append(1) or (plan[0], {}, plan[2], plan[1], ()))
        compiled = SimpleNamespace(voice=[("a.mp3", 0.0, "T", None)], seconds=2.0, lines=[], times=[], spans=[])
        scene_sizes = []

        def build_scene(*args, picture_sizes):
            scene_sizes.append(picture_sizes)
            return "scene", 2.0

        scenes = SimpleNamespace(build_scene=build_scene, subtitle_setup=lambda *a: ())
        audio = SimpleNamespace(plan_sounds=lambda *a: (), plan_loudness=lambda spec: None)
        builder = TimelineVideoBuilder(analyst, SimpleNamespace(compile=lambda *a: compiled), scenes, audio, SimpleNamespace(read_data=lambda *a: _Spec()), None,
                                       SimpleNamespace(cues=lambda lines: []), None, None, dry=True)
        with patch.object(timeline_video_builder, "scene_data", lambda *a: {}):
            built = builder.build(_Project())
        self.assertEqual((len(calls), built.plan), (1, plan))
        self.assertEqual(scene_sizes, [plan[2]])


class _Recording(RecordingReporter):
    def __init__(self):
        super().__init__()
        self.findings = []

    def record_finding(self, code, severity, *rest):
        self.findings.append((code, severity, rest))


class _FakeLinter(TimelineLinter):
    def __init__(self, severity):
        self.severity, self.seen = severity, []

    def findings(self, built, project, pack):
        self.seen.append(pack)
        return [Finding("LINT-DWELL", "too long", None, 1.0, self.severity, "t.json", "t.json#/tracks/0/clips/0", "cut sooner")]


class TestBuildCommandWiring(unittest.TestCase):
    """VK-178: `video-build` runs the timeline lint beside the scene lint, reports it with its pointer and fix, and stops only on an error."""

    def run_lint(self, severity):
        said, fake, pack = _Recording(), _FakeLinter(severity), NichePack("n")
        compose = lambda *a, **k: (SimpleNamespace(scene=None), None, SimpleNamespace(run=lambda scene: []))
        command = video_build_cli.StandardBuildCommand(SimpleNamespace(load=lambda folder: _Project()), SimpleNamespace(load=lambda niche: pack), said, None, None, None, None, None,
                                                       lambda folder: Path("."), timeline_linter=fake)
        with patch.object(video_build_cli, "compose_video", compose):
            code = command.run(BuildOptions(Path("."), lint_only=True, repo=Path(".")))
        return code, said, fake, pack

    def test_vk178_a_warning_is_reported_with_pointer_and_fix_and_does_not_stop(self):
        code, said, fake, pack = self.run_lint("warning")
        self.assertEqual((code, fake.seen), (0, [pack]))
        self.assertEqual(said.findings[0][:2], ("LINT-DWELL", "warning"))
        self.assertIn("t.json#/tracks/0/clips/0", said.findings[0][2])
        self.assertIn("cut sooner", said.findings[0][2])

    def test_vk178_an_error_stops_the_build_with_exit_1(self):
        self.assertEqual(self.run_lint("error")[0], 1)


if __name__ == "__main__":
    unittest.main()
