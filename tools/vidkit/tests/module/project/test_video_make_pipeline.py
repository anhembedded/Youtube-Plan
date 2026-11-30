"""Pure module tests for StandardMakeCommand using test doubles (EPIC-016C, AC-3)."""
from __future__ import annotations

from pathlib import Path
import unittest
from unittest import mock

from vidkit.core import MediaFacts, Reporter
from vidkit.project.contracts.commands import BuildCommand, SubtitlesCommand
from vidkit.project.contracts.review import VideoReviewer
from vidkit.project.impl.video_make_cli import StandardMakeCommand
from vidkit.project.models.niche_pack import AssetSettings, JoinSettings, LintSettings, MapPolicy, NichePack, ScriptTemplate, SubtitleStyle, VoiceSettings
from vidkit.project.models.options import BuildOptions, MakeOptions, ReviewOptions, ReviewResult, SubtitlesOptions
from vidkit.project.models.video_project import VideoProject
from vidkit.qa import CheckRow, Finding, Levels


class FakeReporter(Reporter):
    def __init__(self) -> None:
        self.messages: list[str] = []

    def info(self, message: str) -> None:
        self.messages.append(message)

    def warn(self, message: str) -> None:
        self.messages.append(f"WARN: {message}")


class FakeProjectLoader:
    def __init__(self, project: VideoProject) -> None:
        self._project = project

    def load(self, folder: Path) -> VideoProject:
        return self._project


class FakePackLoader:
    def __init__(self, pack: NichePack) -> None:
        self._pack = pack

    def load(self, name: str) -> NichePack:
        return self._pack


class FakeChecker:
    def __init__(self, problems: list[Finding] | None = None) -> None:
        self.problems = problems or []
        self.called = False

    def check(self, project) -> list[Finding]:
        self.called = True
        return self.problems


class FakeSubtitlesCommand(SubtitlesCommand):
    def __init__(self, exit_code: int = 0) -> None:
        self.exit_code = exit_code
        self.called = False
        self.received_options: SubtitlesOptions | None = None

    def run(self, options: SubtitlesOptions) -> int:
        self.called = True
        self.received_options = options
        return self.exit_code


class FakeBuildCommand(BuildCommand):
    def __init__(self, exit_code: int = 0) -> None:
        self.exit_code = exit_code
        self.called = False
        self.received_options: BuildOptions | None = None

    def run(self, options: BuildOptions) -> int:
        self.called = True
        self.received_options = options
        return self.exit_code


class FakeReviewer(VideoReviewer):
    def __init__(self, result: ReviewResult | None = None) -> None:
        self.result = result or ReviewResult(
            rows=(CheckRow("AU-1", "Loudness", "-18 LUFS", "PASS"),),
            facts=MediaFacts(1080, 1920, 30.0, 10.0, 300, 1000),
            levels=Levels(-18.0, 0.0, -18.0),
            exit_code=0,
        )
        self.called = False
        self.received_options: ReviewOptions | None = None

    def review(self, options: ReviewOptions) -> ReviewResult:
        self.called = True
        self.received_options = options
        return self.result


class FakeManifest:
    NAME = "build-manifest.json"

    def __init__(self) -> None:
        self.written: list[tuple] = []

    def check(self, project) -> list:
        return ["STALE"]

    def write(self, project, video, facts, levels, rows, sampler=None, delivery=None, srt=None) -> Path:
        self.written.append((project, video, facts, levels, rows))
        return Path("fake/manifest.json")


class TestVideoMakePipeline(unittest.TestCase):
    def setUp(self) -> None:
        self.project = VideoProject(
            id="VP-001",
            name="test",
            niche="AMN-8",
            lang="en",
            width=1080,
            height=1920,
            fps=30,
            folder=Path("fake"),
            script=Path("fake/script.md"),
            voice=Path("fake/v.mp3"),
            subtitles=Path("fake/s.srt"),
            images=Path("fake/images"),
            sounds=Path("fake/sounds"),
            legacy_segments=None,
            output=Path("fake/out"),
            register=Path("fake/assets.csv"),
            scenes=Path("fake/sc.json"),
            music=None,
            music_dir=Path("fake/music"),
        )
        pack = mock.MagicMock()
        pack.script.dropped = ()
        pack.script.heading = r"^## 2[.]"
        pack.script.name_pattern = r"SC-\d+"
        pack.script.column = "Voice"
        self.pack_loader = FakePackLoader(pack)
        self.project_loader = FakeProjectLoader(self.project)
        self.reporter = FakeReporter()
        self.options = MakeOptions(folder=Path("fake"), repo=Path("repo"))

    def test_pipeline_runs_all_5_steps_in_sequence_on_success(self):
        """AC-3: Full successful pipeline execution."""
        checker = FakeChecker()
        subs = FakeSubtitlesCommand(exit_code=0)
        build = FakeBuildCommand(exit_code=0)
        reviewer = FakeReviewer()
        manifest = FakeManifest()

        cmd = StandardMakeCommand(
            project_loader=self.project_loader,
            pack_loader=self.pack_loader,
            checker_factory=lambda _: checker,
            manifest_factory=lambda _: manifest,
            subtitles_cmd=subs,
            build_cmd=build,
            reviewer=reviewer,
            reporter=self.reporter,
            repo_finder=lambda p: Path("repo"),
        )
        code = cmd.run(self.options)
        self.assertEqual(code, 0)
        self.assertTrue(checker.called)
        self.assertTrue(subs.called)
        self.assertTrue(build.called)
        self.assertTrue(reviewer.called)
        self.assertEqual(len(manifest.written), 1)

        output = "\n".join(self.reporter.messages)
        self.assertIn("== step 1: check the inputs", output)
        self.assertIn("== step 2: subtitles", output)
        self.assertIn("== step 3: build, lint, render and check the file", output)
        self.assertIn("== step 4: review the video and draw the sheets", output)
        self.assertIn("== step 5: manifest", output)

    def test_pipeline_stops_immediately_when_step1_checker_fails(self):
        """AC-3: Error in step 1 aborts pipeline."""
        checker = FakeChecker(problems=[Finding("ERR", "bad file", "VP-001", None, severity="error")])
        subs = FakeSubtitlesCommand()
        build = FakeBuildCommand()
        reviewer = FakeReviewer()
        manifest = FakeManifest()

        cmd = StandardMakeCommand(
            project_loader=self.project_loader,
            pack_loader=self.pack_loader,
            checker_factory=lambda _: checker,
            manifest_factory=lambda _: manifest,
            subtitles_cmd=subs,
            build_cmd=build,
            reviewer=reviewer,
            reporter=self.reporter,
            repo_finder=lambda p: Path("repo"),
        )
        code = cmd.run(self.options)
        self.assertEqual(code, 1)
        self.assertTrue(checker.called)
        self.assertFalse(subs.called)
        self.assertFalse(build.called)
        self.assertFalse(reviewer.called)
        self.assertEqual(len(manifest.written), 0)

    def test_pipeline_stops_when_subtitles_fails(self):
        """AC-3: Error in step 2 aborts pipeline."""
        checker = FakeChecker()
        subs = FakeSubtitlesCommand(exit_code=1)
        build = FakeBuildCommand()
        reviewer = FakeReviewer()
        manifest = FakeManifest()

        cmd = StandardMakeCommand(
            project_loader=self.project_loader,
            pack_loader=self.pack_loader,
            checker_factory=lambda _: checker,
            manifest_factory=lambda _: manifest,
            subtitles_cmd=subs,
            build_cmd=build,
            reviewer=reviewer,
            reporter=self.reporter,
            repo_finder=lambda p: Path("repo"),
        )
        code = cmd.run(self.options)
        self.assertEqual(code, 1)
        self.assertTrue(subs.called)
        self.assertFalse(build.called)
        self.assertFalse(reviewer.called)
        self.assertEqual(len(manifest.written), 0)

    def test_pipeline_stops_when_build_fails(self):
        """AC-3: Error in step 3 aborts pipeline."""
        checker = FakeChecker()
        subs = FakeSubtitlesCommand(exit_code=0)
        build = FakeBuildCommand(exit_code=1)
        reviewer = FakeReviewer()
        manifest = FakeManifest()

        cmd = StandardMakeCommand(
            project_loader=self.project_loader,
            pack_loader=self.pack_loader,
            checker_factory=lambda _: checker,
            manifest_factory=lambda _: manifest,
            subtitles_cmd=subs,
            build_cmd=build,
            reviewer=reviewer,
            reporter=self.reporter,
            repo_finder=lambda p: Path("repo"),
        )
        code = cmd.run(self.options)
        self.assertEqual(code, 1)
        self.assertTrue(build.called)
        self.assertFalse(reviewer.called)
        self.assertEqual(len(manifest.written), 0)

    def test_pipeline_records_manifest_and_exits_1_when_review_has_flag(self):
        """AC-3: Step 4 review FLAG exits 1 but records manifest in step 5."""
        checker = FakeChecker()
        subs = FakeSubtitlesCommand(exit_code=0)
        build = FakeBuildCommand(exit_code=0)
        flag_result = ReviewResult(
            rows=(CheckRow("AU-1", "Loudness", "-10 LUFS", "FLAG"),),
            facts=MediaFacts(1080, 1920, 30.0, 10.0, 300, 1000),
            levels=Levels(-10.0, 2.0, -10.0),
            exit_code=1,
        )
        reviewer = FakeReviewer(result=flag_result)
        manifest = FakeManifest()

        cmd = StandardMakeCommand(
            project_loader=self.project_loader,
            pack_loader=self.pack_loader,
            checker_factory=lambda _: checker,
            manifest_factory=lambda _: manifest,
            subtitles_cmd=subs,
            build_cmd=build,
            reviewer=reviewer,
            reporter=self.reporter,
            repo_finder=lambda p: Path("repo"),
        )
        code = cmd.run(self.options)
        self.assertEqual(code, 1)
        self.assertTrue(reviewer.called)
        self.assertEqual(len(manifest.written), 1)
        # Verify facts, levels, rows were passed directly to manifest.write without re-running probe
        written_facts = manifest.written[0][2]
        written_levels = manifest.written[0][3]
        written_rows = manifest.written[0][4]
        self.assertEqual(written_facts, flag_result.facts)
        self.assertEqual(written_levels, flag_result.levels)
        self.assertEqual(written_rows, flag_result.rows)
