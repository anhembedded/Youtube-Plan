import json
import tempfile
import unittest
from pathlib import Path

from tests.fakes.doubles import FACTS_OK, FakeImageSource, FakeStopwatch, FixedClock, FixedProbe, RecordingEncoder, RecordingReporter, make_ctx, make_picture
from vidkit.audio import WaveTrackWriter
from vidkit.core import MediaFacts, VidkitError
from vidkit.core import Composition, PillowTextRenderer
from vidkit.niche import SingleObjectUseCase
from vidkit.project import BuildRequest, Dependencies, JsonManifestWriter, StandardClipBuilder
from vidkit.qa import CheckFailed, LintFailed, ProbeFactsChecker, RuleLinter, SourceLineRule
from vidkit.render import FrameSceneRenderer


class TestProject(unittest.TestCase):
    def test_manifest_content_with_fixed_clock(self):
        """VK-31 (part): schema version, time, duration and a 12-character hash."""
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "v.mp4").write_bytes(b"abc")
            m = JsonManifestWriter(FixedClock()).write(d / "m.json", d / "v.mp4", FACTS_OK)
            doc = json.loads(m.read_text())
        self.assertEqual((doc["schema"], doc["built_at"], doc["output"]["duration_s"]), (1, "2026-01-02T03:04:05Z", 2.0))
        self.assertEqual(len(doc["output"]["sha256_12"]), 12)

    def _builder(self, enc, ctx, facts=MediaFacts(270, 480, 30.0, 2.0, 1, 1)):
        probe = FixedProbe(facts)
        return StandardClipBuilder(Dependencies(ctx, FakeImageSource(make_picture()), SingleObjectUseCase(), RuleLinter((SourceLineRule(),)),
                                                FrameSceneRenderer(FakeStopwatch()), enc, WaveTrackWriter(), ProbeFactsChecker(probe), probe,
                                                JsonManifestWriter(FixedClock())))

    def test_build_prints_one_check_line(self):
        """The build reports one line saying whether the file matches its composition."""
        ctx, enc = make_ctx(), RecordingEncoder()
        with tempfile.TemporaryDirectory() as tmp:
            result = self._builder(enc, ctx).build(BuildRequest(Path("x.png"), "Hi", "S", Path(tmp), Composition(270, 480, 30, 2.0)))
            self.assertTrue(result.manifest.is_file())
        checks = [m for m in ctx.reporter.infos if m.startswith("check:")]
        self.assertEqual(len(checks), 1)
        self.assertIn("OK", checks[0])
        self.assertEqual(len(enc.frames), 60)

    def test_build_stops_on_lint_failure(self):
        """VK-16: an empty source stops the build before any frame is rendered (the use case refuses it first, as the other four do; the source line rule of the lint is the
        second line of defence for a scene that is built some other way)."""
        ctx, enc = make_ctx(), RecordingEncoder()
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(VidkitError):
                self._builder(enc, ctx).build(BuildRequest(Path("x.png"), "Hi", " ", Path(tmp), Composition(270, 480, 30, 2.0)))
        self.assertEqual(enc.calls, [])

    def test_wrong_file_facts_fail_the_build(self):
        """Invariant 4: a file that does not match its composition is an error, never a green build."""
        ctx = make_ctx()
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(CheckFailed):
                self._builder(RecordingEncoder(), ctx, MediaFacts(720, 1280, 25.0, 3.0, 1, 0)).build(
                    BuildRequest(Path("x.png"), "Hi", "S", Path(tmp), Composition(270, 480, 30, 2.0)))
