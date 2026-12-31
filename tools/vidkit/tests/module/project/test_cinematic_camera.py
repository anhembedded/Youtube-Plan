from dataclasses import replace
import unittest

from tests.fakes.doubles import make_ctx
from tests.module.project.test_comic_factories import scope
from vidkit.core import Composition, LinearEasing, PillowFrameBlender, VidkitError
from vidkit.project.impl.cinematic_continuity import check_cinematic_continuity, continuity_report
from vidkit.project.impl.cinematic_factory import CinematicFullbleedFactory
from vidkit.scene import Crossfade, Join, LayeredScene, SequentialScene, Slot


def make_layer(zoom_from, zoom_to, *, focal=0.5, pan=0, group="", render_seconds=4.0):
    item = {"fx": "cinematic-fullbleed", "picture": "VA-01", "focal": [focal, 0.5],
            "grade": "none", "grain": 0, "vignette": 0, "letterbox_ratio": 0,
            "camera": {"move": "pan", "zoom_from": zoom_from, "zoom_to": zoom_to,
                       "easing": "linear", "continuity": group, "pan_x": pan}}
    return CinematicFullbleedFactory().make(
        item, replace(scope(), slot_seconds=4.0, render_seconds=render_seconds))


def sequence(first, second, join=Join(0)):
    size = (320, 180)
    left = LayeredScene("A", Composition(*size, 10, 4 + join.frames / 10), (first,))
    right = LayeredScene("B", Composition(*size, 10, 4), (second,))
    return SequentialScene("trial", Composition(*size, 10, 8), (left, right),
                           (Slot(0, 40), Slot(40, 40)), (join,), LinearEasing())


class TestCinematicCamera(unittest.TestCase):
    def test_linear_camera_finishes_in_slot_and_holds_through_dissolve(self):
        first = make_layer(1.0, 1.04, render_seconds=5.5)
        self.assertAlmostEqual(64 / first.crop_at(4, (320, 180)).width, 1.04)
        self.assertEqual(first.crop_at(4, (320, 180)), first.crop_at(5.4, (320, 180)))
        second = make_layer(1.04, 1.06)
        scene = sequence(first, second, Join(15, Crossfade(PillowFrameBlender())))
        expected = 40, 60, 90
        for time in (3.9, 4, 4.7, 5.4, 5.5):
            with self.subTest(time=time):
                self.assertEqual(scene.frame(time, make_ctx()).getpixel((160, 90))[:3], expected)

    def test_continuity_accepts_matching_crop_and_speed(self):
        first = make_layer(1.04, 1.05, focal=0.495, pan=0.01, group="master")
        second = make_layer(1.05, 1.06, focal=0.505, pan=0.01, group="master")
        check_cinematic_continuity(sequence(first, second))

    def test_continuity_detects_reset_and_reversal(self):
        first = make_layer(1.04, 1.05, focal=0.5, pan=0.02, group="master")
        second = make_layer(1.05, 1.04, focal=0.5, pan=0.02, group="master")
        with self.assertRaisesRegex(VidkitError, "crop jumps.*reverses"):
            check_cinematic_continuity(sequence(first, second))

    def test_legacy_undeclared_same_master_dissolve_allowed_but_reported(self):
        first = make_layer(1.06, 1.015, focal=0.5, pan=0.0, group="")
        second = make_layer(1.0, 1.055, focal=0.5, pan=0.0, group="")
        video = sequence(first, second, Join(15, Crossfade(PillowFrameBlender())))
        # Legacy invariant: undeclared dissolves on VP-906 must still build without raising.
        check_cinematic_continuity(video)
        report = continuity_report(video)
        self.assertGreaterEqual(report["reversals"], 1)
        self.assertGreaterEqual(report["boundary_jumps"], 1)
        self.assertGreater(report["max_jump"], 0.01)

    def test_offcenter_macro_push_depth_progress_stays_monotonic(self):
        item = {"fx": "cinematic-fullbleed", "picture": "VA-01", "focal": [0.8, 0.5],
                "camera": {"move": "macro-push", "zoom_from": 1.0, "zoom_to": 1.12, "pan_x": 0.02, "easing": "linear"}}
        layer = CinematicFullbleedFactory().make(item, replace(scope(), slot_seconds=4.0, render_seconds=4.0))
        p_start = layer.camera_state_at(0.0, (320, 180))[6]
        p_mid = layer.camera_state_at(2.0, (320, 180))[6]
        p_end = layer.camera_state_at(4.0, (320, 180))[6]
        self.assertLess(p_start, p_mid)
        self.assertLess(p_mid, p_end)

    def test_camera_rejects_typo_and_ease_alias_loudly(self):
        for bad_key, expected in (("easng", "easing"), ("ease", "easing")):
            item = {"fx": "cinematic-fullbleed", "picture": "VA-01", "camera": {bad_key: "linear"}}
            with self.subTest(bad_key=bad_key), self.assertRaises(VidkitError) as ctx:
                CinematicFullbleedFactory().make(item, replace(scope(), slot_seconds=4.0, render_seconds=4.0))
            self.assertIn(expected, str(ctx.exception.fix))

    def test_undeclared_continuity_findings_and_strict_mode(self):
        from vidkit.project.impl.cinematic_continuity import continuity_findings
        first = make_layer(1.06, 1.015, focal=0.5, pan=0.0, group="")
        second = make_layer(1.0, 1.055, focal=0.5, pan=0.0, group="")
        video = sequence(first, second, Join(15, Crossfade(PillowFrameBlender())))
        self.assertTrue(continuity_findings(video))
        with self.assertRaisesRegex(VidkitError, "cinematic continuity"):
            check_cinematic_continuity(video, strict=True)

    def test_regression_depth_stack_continuity_and_hero_exit(self):
        """Regression (2026-12-30): depth_stack parallax resets across clips and snaps to 0 when exiting hero."""
        from PIL import Image
        from vidkit.core import Picture
        size = (64, 64)
        master = Picture(Image.new("RGB", size, (10, 20, 30)), (0, 0, 0))
        bg = Picture(Image.new("RGBA", size, (20, 30, 40, 255)), (0, 0, 0))
        sub = Picture(Image.new("RGBA", size, (200, 100, 50, 128)), (0, 0, 0))
        sc = replace(scope(), slot_seconds=4.0, render_seconds=4.0,
                     pictures={"VA-01": master, "bg": bg, "sub": sub})

        def make_depth_layer(stack, *, group="hero"):
            item = {"fx": "cinematic-fullbleed", "picture": "VA-01", "focal": [0.5, 0.5],
                    "grade": "none", "grain": 0, "vignette": 0, "letterbox_ratio": 0,
                    "camera": {"move": "quiet-hold", "zoom_from": 1.0, "zoom_to": 1.0,
                               "easing": "linear", "continuity": group},
                    **({"depth_stack": stack} if stack is not None else {})}
            return CinematicFullbleedFactory().make(item, sc)

        # Default parallax_px resets between chained clips -> error.
        reset_a = make_depth_layer([{"picture": "bg", "role": "background"},
                                    {"picture": "sub", "role": "subject", "parallax_px": 16}])
        reset_b = make_depth_layer([{"picture": "bg", "role": "background"},
                                    {"picture": "sub", "role": "subject", "parallax_px": 16}])
        with self.assertRaisesRegex(VidkitError, "depth plate position jumps"):
            check_cinematic_continuity(sequence(reset_a, reset_b))

        # Chained parallax_from/parallax_to matches seamlessly across clips.
        chain_a = make_depth_layer([{"picture": "bg", "role": "background"},
                                    {"picture": "sub", "role": "subject", "parallax_from": -8, "parallax_to": 0}])
        chain_b = make_depth_layer([{"picture": "bg", "role": "background"},
                                    {"picture": "sub", "role": "subject", "parallax_from": 0, "parallax_to": 8}])
        check_cinematic_continuity(sequence(chain_a, chain_b))

        # Exiting hero with non-zero end parallax into flat clip -> error naming exit snap.
        flat = make_depth_layer(None)
        with self.assertRaisesRegex(VidkitError, "exiting hero"):
            check_cinematic_continuity(sequence(reset_a, flat))

        # Exiting hero after returning parallax to 0 -> seamless pass.
        check_cinematic_continuity(sequence(chain_a, flat))

    def test_regression_lint_cam_cont_fails_build_as_error(self):
        """Regression (2026-12-30): LINT-CAM-CONT must be an error (exit 1), not a warning."""
        from pathlib import Path
        from types import SimpleNamespace
        from unittest.mock import patch
        from vidkit.core import Reporter
        from vidkit.project.impl.video_build_cli import StandardBuildCommand
        from vidkit.project.models.options import BuildOptions

        class RecordingReporter(Reporter):
            def __init__(self):
                self.lines = []
                self.findings = []

            def info(self, message):
                self.lines.append(message)

            def warn(self, message):
                self.lines.append(message)

            def error(self, message):
                self.lines.append(message)

            def record_finding(self, code, severity, message, scene=None, second=None, file=None, fix=None, pointer=None):
                self.findings.append((code, severity, message))

        first = make_layer(1.06, 1.015, focal=0.5, pan=0.0, group="")
        second = make_layer(1.0, 1.055, focal=0.5, pan=0.0, group="")
        video = sequence(first, second, Join(0))
        built = SimpleNamespace(scene=video, origins={}, motion_texts={})
        fake_linter = SimpleNamespace(run=lambda _s: [])
        fake_timeline_linter = SimpleNamespace(findings=lambda _b, _p, _pk: [])
        fake_project = SimpleNamespace(niche="test", width=320, height=180, folder=Path("."))
        reporter = RecordingReporter()
        cmd = StandardBuildCommand(
            project_loader=SimpleNamespace(load=lambda _f: fake_project),
            pack_loader=SimpleNamespace(load=lambda _n: SimpleNamespace()),
            reporter=reporter,
            renderer=None, probe=None, sound_mixer=None, srt_reader=None, srt_writer=None,
            repo_finder=lambda _f: Path("."),
            timeline_linter=fake_timeline_linter,
        )
        with patch("vidkit.project.impl.video_build_cli.compose_video", return_value=(built, None, fake_linter)):
            code = cmd.run(BuildOptions(folder=Path("."), lint_only=True))
        self.assertEqual(code, 1)
        cam_findings = [f for f in reporter.findings if f[0] == "LINT-CAM-CONT"]
        self.assertTrue(cam_findings)
        self.assertTrue(all(f[1] == "error" for f in cam_findings))
        self.assertTrue(any(line.startswith("ERROR LINT-CAM-CONT") for line in reporter.lines))

    def test_regression_easing_hold_frame_unified(self):
        """Regression (2026-12-30, RF-04): all easings hold final frame through dissolve."""
        for easing in ("linear", "smooth", "through"):
            item = {"fx": "cinematic-fullbleed", "picture": "VA-01", "focal": [0.5, 0.5],
                    "grade": "none", "grain": 0, "vignette": 0, "letterbox_ratio": 0,
                    "camera": {"move": "pan", "zoom_from": 1.0, "zoom_to": 1.04, "easing": easing}}
            cam = CinematicFullbleedFactory().make(item, replace(scope(), slot_seconds=4.0, render_seconds=5.5))
            with self.subTest(easing=easing):
                self.assertEqual(cam.crop_at(4.0, (320, 180)), cam.crop_at(5.4, (320, 180)))

    def test_regression_depth_scale_jump_exiting_hero(self):
        """Regression (2026-12-30, RF-12): scale jump exiting hero depth_stack to flat is rejected."""
        from PIL import Image
        from vidkit.core import Picture
        size = (64, 64)
        master = Picture(Image.new("RGB", size, (10, 20, 30)), (0, 0, 0))
        bg = Picture(Image.new("RGBA", size, (20, 30, 40, 255)), (0, 0, 0))
        sub = Picture(Image.new("RGBA", size, (200, 100, 50, 128)), (0, 0, 0))
        sc = replace(scope(), slot_seconds=4.0, render_seconds=4.0,
                     pictures={"VA-01": master, "bg": bg, "sub": sub})
        hero = CinematicFullbleedFactory().make(
            {"fx": "cinematic-fullbleed", "picture": "VA-01", "focal": [0.5, 0.5],
             "grade": "none", "grain": 0, "vignette": 0, "letterbox_ratio": 0,
             "camera": {"move": "quiet-hold", "zoom_from": 1.0, "zoom_to": 1.0, "easing": "linear", "continuity": "h"},
             "depth_stack": [{"picture": "bg", "role": "background"},
                             {"picture": "sub", "role": "subject", "parallax_px": 0, "scale_from": 1.0, "scale_to": 1.15}]},
            sc,
        )
        flat = CinematicFullbleedFactory().make(
            {"fx": "cinematic-fullbleed", "picture": "VA-01", "focal": [0.5, 0.5],
             "grade": "none", "grain": 0, "vignette": 0, "letterbox_ratio": 0,
             "camera": {"move": "quiet-hold", "zoom_from": 1.0, "zoom_to": 1.0, "easing": "linear", "continuity": "h"}},
            sc,
        )
        with self.assertRaisesRegex(VidkitError, "scale jumps"):
            check_cinematic_continuity(sequence(hero, flat))

    def test_regression_continuous_shot_span_offset_and_comic_phase(self):
        """Regression (2026-12-30, RF-01/RF-23): span_offset keeps camera and comic sine phase continuous."""
        from PIL import Image
        from vidkit.comic import MasterFrameMotionLayer
        from vidkit.core import Picture, Span
        from vidkit.fx import CinematicFullbleed
        from tests.unit.fx.test_cinematic_fullbleed import FakePicture, FakeSampler
        a = CinematicFullbleed(FakePicture(), (0.0, 4.0), "", FakeSampler(),
                               camera={"move": "pan", "zoom_from": 1.0, "zoom_to": 1.04, "easing": "linear"},
                               span_offset=0.0, total_seconds=8.0)
        b = CinematicFullbleed(FakePicture(), (0.0, 4.0), "", FakeSampler(),
                               camera={"move": "pan", "zoom_from": 1.0, "zoom_to": 1.04, "easing": "linear"},
                               span_offset=4.0, total_seconds=8.0)
        self.assertAlmostEqual(a.camera_progress(4.0), b.camera_progress(0.0), places=8)
        self.assertAlmostEqual(a.camera_progress(4.0), 0.5, places=8)
        # Verify clamp warnings are emitted by continuity_lint_findings (RF-05, including focal).
        from vidkit.project.impl.cinematic_continuity import continuity_lint_findings
        clamped = CinematicFullbleed(FakePicture(), (0.0, 4.0), "", FakeSampler(),
                                     focal=(1.2, -0.1),
                                     camera={"move": "pan", "zoom_from": 1.15, "zoom_to": 1.0, "pan_x": 0.08},
                                     grain=5)
        self.assertTrue(any("zoom" in w for w in clamped.clamp_warnings))
        self.assertTrue(any("pan_x" in w for w in clamped.clamp_warnings))
        self.assertTrue(any("focal" in w for w in clamped.clamp_warnings))
        self.assertTrue(any("grain" in w for w in clamped.clamp_warnings))
        clamp_video = sequence(clamped, make_layer(1.0, 1.0), Join(0))
        lint_clamps = [f for f in continuity_lint_findings(clamp_video) if f.code == "LINT-CLAMP"]
        self.assertGreaterEqual(len(lint_clamps), 4)
        self.assertTrue(all(f.severity == "warning" for f in lint_clamps))
        # Verify real pixel phase continuity in MasterFrameMotionLayer.draw() across split beats (RF-23).
        from vidkit.core import PillowCanvas
        pic_img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
        pic_img.putpixel((32, 32), (255, 0, 0, 255))
        pic = Picture(pic_img, (0, 0, 0))
        m_a = MasterFrameMotionLayer(pic, Span(0.0, 1.0), motion_kind="parallax", amplitude_ratio=0.1, period_seconds=4.0)
        m_b = MasterFrameMotionLayer(pic, Span(0.0, 1.0), motion_kind="parallax", amplitude_ratio=0.1, period_seconds=4.0, span_offset=0.5, total_seconds=4.0)
        c_a, c_b = PillowCanvas((64, 64), (0, 0, 0), clear=True), PillowCanvas((64, 64), (0, 0, 0), clear=True)
        m_a.draw(c_a, 0.5, make_ctx())
        m_b.draw(c_b, 0.0, make_ctx())
        self.assertEqual(list(c_a.image.get_flattened_data()), list(c_b.image.get_flattened_data()))
        # Assert actual red pixel shifted off x=32!
        self.assertNotEqual(max(range(64), key=lambda x: c_b.image.getpixel((x, 32))[0]), 32)

    def test_regression_mask_and_look_drift_finding_arg_order(self):
        """Regression (2026-12-30, RF-21): MaskSubjectRule & LookDriftRule must pass Finding(code, message, scene, second, severity=...)."""
        from PIL import Image
        from vidkit.core import Composition, Picture, PillowBlender, Span
        from vidkit.fx import ImageLayer
        from vidkit.qa import LookDriftRule, MaskSubjectRule
        from vidkit.scene import LayeredScene, MaskedLayer
        pic = Picture(Image.new("RGBA", (8, 8), (250, 20, 20, 255)), (0, 0, 0))
        masked = MaskedLayer(ImageLayer(pic, Span(0.0, 1.0), ""), PillowBlender(), missing_subject="ghost")
        scene = LayeredScene("SC-1", Composition(8, 8, 10, 1.0), (masked,))
        mask_hits = MaskSubjectRule().check(scene)
        self.assertEqual(len(mask_hits), 1)
        self.assertEqual(mask_hits[0].severity, "error")
        self.assertIsInstance(mask_hits[0].second, (int, float))
        self.assertIn("ghost", mask_hits[0].message)
        drift_hits = LookDriftRule(target_warmth=0.0, max_drift=10.0, ctx=make_ctx()).check(scene)
        self.assertEqual(len(drift_hits), 1)
        self.assertEqual(drift_hits[0].severity, "warning")
        self.assertIsInstance(drift_hits[0].second, (int, float))
        self.assertEqual(drift_hits[0].severity.upper(), "WARNING")

    def test_regression_omitted_transition_is_hard_cut(self):
        """Regression (2026-12-30, RF-17): omitted transition on clip k >= 1 produces hard cut (None)."""
        from vidkit.timeline import EditDefaults, JsonEditParser, SceneEditCompiler
        from vidkit.timeline.contracts.key_catalogue import KeyCatalogue
        from vidkit.timeline.impl.graph_edit_resolver import GraphEditResolver
        from vidkit.timeline.impl.ratio_frame_fitter import RatioFrameFitter
        k = type("K", (KeyCatalogue,), {"unknown": lambda self, fx, layer: ()})()
        data = {
            "schema": "timeline/1",
            "pictures": {"P": {"file": "p.png"}},
            "tracks": [{"name": "v", "kind": "video", "clips": [
                {"id": "A", "picture": "P", "duration": 2},
                {"id": "B", "picture": "P", "duration": 2},
            ]}],
        }
        spec = JsonEditParser().parse(data, "t", k)
        out = SceneEditCompiler(RatioFrameFitter()).compile(
            spec, GraphEditResolver().resolve(spec, {}), {"P": (2000, 1000)}, (1000, 1000),
            EditDefaults("FX-11", 0.5, (), "smooth", (12.0, 30.0), 22.0),
        )
        self.assertNotIn("join", out.scenes[1])
        # End-to-end regression (2026-12-31): omitted transition must remain Join(0) after scene_data -> SceneFileReader -> ProjectSceneBuilder,
        # never falling back to NichePack.join (FX-11 / 0.5 s dissolve).
        from pathlib import Path
        from vidkit.project.impl.project_scene_builder import ProjectSceneBuilder
        from vidkit.project.impl.scene_file_reader import SceneFileReader
        from vidkit.project.impl.timeline_scene_data import scene_data
        from vidkit.project.models.niche_pack import JoinSettings, NichePack
        sd = scene_data(spec, out, {"P": (2000, 1000)}, Path("."), Path("."))
        self.assertEqual(sd["scenes"][1]["join"], {"fx": "FX-11", "seconds": 0.0})
        reader_spec = SceneFileReader().read_data(sd, "t")
        builder = ProjectSceneBuilder.__new__(ProjectSceneBuilder)
        builder._pack = NichePack("N", join=JoinSettings("FX-11", 0.5))
        self.assertEqual(builder._join(reader_spec.scenes[1].join, 10).frames, 0)

