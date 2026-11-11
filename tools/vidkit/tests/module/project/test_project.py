import json
import tempfile
import unittest
from pathlib import Path

from tests.fakes.doubles import FACTS_OK, FakeImageSource, FixedClock, FixedProbe, RecordingEncoder, RecordingReporter, make_ctx, make_picture
from vidkit.audio import WaveTrackWriter
from vidkit.core import MediaFacts
from vidkit.core import Composition, PillowTextRenderer
from vidkit.niche import SingleObjectUseCase
from vidkit.project import BuildRequest, Dependencies, JsonManifestWriter, StandardClipBuilder
from vidkit.qa import ProbeFactsChecker, RuleLinter, SourceLineRule
from vidkit.render import FrameSceneRenderer


class TestProject(unittest.TestCase):
    def test_manifest_content_with_fixed_clock(self):
        """VK-31 (part): schema version, time, duration and a 12-character hash."""
        d = Path(tempfile.mkdtemp())
        (d / "v.mp4").write_bytes(b"abc")
        m = JsonManifestWriter(FixedClock()).write(d / "m.json", d / "v.mp4", FACTS_OK)
        doc = json.loads(m.read_text())
        self.assertEqual((doc["schema"], doc["built_at"], doc["output"]["duration_s"]), (1, "2026-01-02T03:04:05Z", 2.0))
        self.assertEqual(len(doc["output"]["sha256_12"]), 12)

    def test_build_prints_one_check_line(self):
        """The build reports one line saying whether the file matches its composition."""
        ctx = make_ctx()
        reporter = ctx.reporter
        enc = RecordingEncoder()
        probe = FixedProbe(MediaFacts(270, 480, 30.0, 2.0, 1, 1))
        deps = Dependencies(ctx, FakeImageSource(make_picture()), SingleObjectUseCase(), RuleLinter((SourceLineRule(),)), FrameSceneRenderer(), enc,
                            WaveTrackWriter(), ProbeFactsChecker(probe), probe, JsonManifestWriter(FixedClock()))
        out = Path(tempfile.mkdtemp())
        result = StandardClipBuilder(deps).build(BuildRequest(Path("x.png"), "Hi", "S", out, Composition(270, 480, 30, 2.0)))
        checks = [m for m in reporter.infos if m.startswith("check:")]
        self.assertEqual(len(checks), 1)
        self.assertIn("OK", checks[0])
        self.assertTrue(result.manifest.is_file())
        self.assertEqual(len(enc.frames), 60)
