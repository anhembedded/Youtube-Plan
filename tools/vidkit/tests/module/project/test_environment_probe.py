"""Module tests for `video-doctor` and `CHECK-MOTION-DEPS`: what this machine has for vidkit (D-191 3.6, VK-111)."""
from __future__ import annotations

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace as NS

from tests.module.project.test_video_project import make
from vidkit.core import VidkitError
from vidkit.media import EncoderChooser
from vidkit.project import JsonNichePackLoader, JsonProjectLoader, JsonReporter, NichePack, SystemEnvironmentProbe, ToolRunner
from vidkit.project.impl.cli import main
from vidkit.project.impl.system_clock import SystemClock
from vidkit.project.impl.video_doctor_cli import StandardDoctorCommand
from vidkit.project.impl.video_project_cli import StandardCheckCommand
from vidkit.project.models.options import CheckOptions, DoctorOptions


class FakeRunner(ToolRunner):
    """Answers for the tools it is given; any other tool is not installed."""

    def __init__(self, **tools: str) -> None:
        self.tools, self.asked = tools, []

    def run(self, command):
        self.asked.append(list(command))
        text = self.tools.get(command[0])
        return None if text is None else (0, text)


class FakePillow:
    def __init__(self, raqm: bool) -> None:
        self._raqm = raqm

    def check(self, name):
        return self._raqm if name == "raqm" else True

    def version(self, name):
        return "0.11.0" if name == "raqm" and self._raqm else ("13.0.0" if name == "pil" else None)


class FakeChooser(EncoderChooser):
    def choose(self, preference):
        return "libx264"


def remotion(repo: Path, modules: bool = True, components: bool = True, bridge: bool = True) -> None:
    root = repo / "tools" / "vidkit" / "remotion"
    root.mkdir(parents=True, exist_ok=True)
    if modules:
        (root / "node_modules").mkdir(exist_ok=True)
    if components:
        (root / "components.json").write_text("{}", encoding="utf-8")
    if bridge:
        (root / "scripts").mkdir(exist_ok=True)
        (root / "scripts" / "render_bridge.mjs").write_text("", encoding="utf-8")


def probe(repo: Path, raqm=True, opencv="5.1", node=True, python=(3, 12, 1), chooser=None, packs=None, **tools):
    runner = FakeRunner(**({"ffmpeg": "ffmpeg version 7", "ffprobe": "ffprobe version 7", **({"node": "v22.0.0"} if node else {})}), **tools)
    return SystemEnvironmentProbe(repo, runner, chooser or FakeChooser(), packs, pillow=FakePillow(raqm), modules=lambda name: opencv, python=python)


def verdicts(rows) -> dict[str, str]:
    return {row.id: row.verdict for row in rows}


class TestEnvironmentProbe(unittest.TestCase):
    def test_a_machine_with_everything_has_only_pass_rows_with_their_versions(self):
        """VK-111: every thing present: `ENV-1` to `ENV-11` are `PASS` and carry versions."""
        with tempfile.TemporaryDirectory() as tmp:
            remotion(Path(tmp))
            rows = probe(Path(tmp)).rows()
            self.assertEqual({row.verdict for row in rows}, {"PASS"})
            self.assertEqual([row.id for row in rows], [f"ENV-{n}" for n in range(1, 12)])
            self.assertIn("3.12.1", rows[0].value)
            self.assertIn("libraqm", rows[2].value)

    def test_a_missing_raqm_is_a_flag_with_the_fix_in_the_row(self):
        """VK-111, CR-1: Pillow without raqm (the Windows case that failed 16 golden frames): `ENV-3` is `FLAG` and says what to do."""
        with tempfile.TemporaryDirectory() as tmp:
            remotion(Path(tmp))
            row = next(r for r in probe(Path(tmp), raqm=False).rows() if r.id == "ENV-3")
            self.assertEqual(row.verdict, "FLAG")
            self.assertIn("libraqm", row.value)
            self.assertIn("missing", row.value)

    def test_a_missing_node_modules_is_info_with_npm_install_and_motion_ready_lists_it(self):
        """VK-111, CR-1, D-193: no `node_modules` (the case that broke `video-frame` after 5.6 s): `ENV-8` is `INFO` (only a project with `motions` needs it) with the `npm install` fix, and `motion_ready()` still names it; with all present it is empty."""
        with tempfile.TemporaryDirectory() as tmp:
            remotion(Path(tmp), modules=False)
            p = probe(Path(tmp))
            self.assertEqual(verdicts(p.rows())["ENV-8"], "INFO")
            self.assertIn("npm install", next(r for r in p.rows() if r.id == "ENV-8").value)
            self.assertTrue(any("node_modules" in line for line in p.motion_ready()))
        with tempfile.TemporaryDirectory() as tmp:
            remotion(Path(tmp))
            self.assertEqual(probe(Path(tmp)).motion_ready(), [])

    def test_missing_ffmpeg_and_remotion_files_are_flags_and_opencv_and_node_are_only_info(self):
        """VK-111, D-193: ffmpeg, ffprobe, `components.json` and `render_bridge.mjs` are required (`FLAG`); OpenCV and Node.js are optional (`INFO`)."""
        with tempfile.TemporaryDirectory() as tmp:
            remotion(Path(tmp), components=False, bridge=False)
            rows = verdicts(SystemEnvironmentProbe(Path(tmp), FakeRunner(), FakeChooser(), pillow=FakePillow(True), modules=lambda n: None, python=(3, 12, 0)).rows())
            self.assertEqual({k: rows[k] for k in ("ENV-4", "ENV-5", "ENV-9", "ENV-10")}, {k: "FLAG" for k in ("ENV-4", "ENV-5", "ENV-9", "ENV-10")})
            self.assertEqual((rows["ENV-6"], rows["ENV-7"]), ("INFO", "INFO"))

    def test_an_old_python_is_a_flag(self):
        """VK-111: below the `requires-python` of the kit."""
        with tempfile.TemporaryDirectory() as tmp:
            remotion(Path(tmp))
            self.assertEqual(verdicts(probe(Path(tmp), python=(3, 10, 4)).rows())["ENV-1"], "FLAG")

    def test_an_encoder_that_cannot_be_chosen_is_a_flag(self):
        """VK-111: the encoder row follows `EncoderChooser`; an error there is a `FLAG`, not a crash."""
        class Broken(EncoderChooser):
            def choose(self, preference):
                raise VidkitError("no encoder works")
        with tempfile.TemporaryDirectory() as tmp:
            remotion(Path(tmp))
            self.assertEqual(verdicts(probe(Path(tmp), chooser=Broken()).rows())["ENV-11"], "FLAG")

    def test_with_a_project_the_font_files_of_its_pack_are_checked(self):
        """VK-111: `ENV-12` is `FLAG` naming the role when a pack font file cannot be found, `PASS` when all are."""
        with tempfile.TemporaryDirectory() as tmp:
            remotion(Path(tmp))
            project = NS(niche="N")
            lost = NichePack("N", fonts={"sans": "NoSuchFont-Regular.ttf"}, font_family="NoSuchFamily")
            row = probe(Path(tmp), packs=NS(load=lambda niche: lost)).rows(project)[-1]
            self.assertEqual((row.id, row.verdict), ("ENV-12", "FLAG"))
            self.assertIn("sans", row.value)
            self.assertEqual(len(probe(Path(tmp), packs=NS(load=lambda niche: lost)).rows()), 11)         # no project: no font row
            found = probe(Path(tmp), packs=NS(load=lambda niche: NichePack("N"))).rows(project)[-1]
            self.assertEqual(found.verdict, "PASS")


class TestDoctorCommand(unittest.TestCase):
    def _run(self, probe_):
        reporter = JsonReporter()
        with contextlib.redirect_stderr(io.StringIO()):
            code = StandardDoctorCommand(lambda repo: probe_, JsonProjectLoader, reporter).run(DoctorOptions(repo=Path(".")))
        return code, reporter.envelope("video-doctor", code)

    def test_exit_is_1_with_a_flag_and_the_rows_are_in_the_json(self):
        """VK-111: a `FLAG` row: exit 1, status `flag`, every row in `rows` with its verdict."""
        with tempfile.TemporaryDirectory() as tmp:
            remotion(Path(tmp), components=False)
            code, out = self._run(probe(Path(tmp)))
        self.assertEqual((code, out["status"]), (1, "flag"))
        self.assertEqual(len(out["rows"]), 11)
        self.assertEqual({r["id"]: r["verdict"] for r in out["rows"]}["ENV-9"], "FLAG")

    def test_only_pass_and_info_exit_0(self):
        """VK-111: only `PASS` and `INFO` rows: exit 0."""
        with tempfile.TemporaryDirectory() as tmp:
            remotion(Path(tmp))
            code, out = self._run(probe(Path(tmp), opencv=None))
        self.assertEqual((code, out["status"]), (0, "ok"))
        self.assertIn("INFO", {r["verdict"] for r in out["rows"]})

    def test_without_node_and_node_modules_the_doctor_exits_0_and_motion_ready_still_names_both(self):
        """VK-111, D-193: no Node.js and no `node_modules` give `INFO` (exit 0) because only a project with `motions` needs them; `motion_ready()`, which `video-check` turns into `CHECK-MOTION-DEPS`, still lists both."""
        with tempfile.TemporaryDirectory() as tmp:
            remotion(Path(tmp), modules=False)
            p = SystemEnvironmentProbe(Path(tmp), FakeRunner(ffmpeg="ffmpeg 6", ffprobe="ffprobe 6"), FakeChooser(), pillow=FakePillow(True), modules=lambda n: "1", python=(3, 12, 0))
            code, out = self._run(p)
            verdict = {r["id"]: r["verdict"] for r in out["rows"]}
            self.assertEqual((code, verdict["ENV-7"], verdict["ENV-8"]), (0, "INFO", "INFO"))
            lines = p.motion_ready()
            self.assertTrue(any("Node.js" in line for line in lines) and any("node_modules" in line for line in lines), lines)

    def test_the_command_runs_from_the_cli_and_gives_the_json_envelope(self):
        """VK-111: `video-doctor --json` on this machine prints one envelope with the 11 rows; the exit code follows the `FLAG` rows."""
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(["video-doctor", "--json"])
        data = json.loads(out.getvalue())
        self.assertEqual((data["command"], len(data["rows"])), ("video-doctor", 11))
        self.assertEqual(code, 1 if any(r["verdict"] == "FLAG" for r in data["rows"]) else 0)


class TestDoctorOutsideARepository(unittest.TestCase):
    """TASK-024 (finding F-06 of the EPIC-034 review, 2026-12-01): `video-doctor` run outside a repository printed only an error and checked nothing."""

    def setUp(self):
        import os
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        here = os.getcwd()
        os.chdir(self._tmp.name)
        self.addCleanup(os.chdir, here)

    def run_doctor(self, project=None):
        reporter, seen = JsonReporter(), []
        def factory(repo):
            seen.append(repo)
            return probe(repo)
        with contextlib.redirect_stderr(io.StringIO()):
            code = StandardDoctorCommand(factory, JsonProjectLoader, reporter).run(DoctorOptions(project=project))
        return code, reporter.envelope("video-doctor", code), seen

    def test_outside_a_repository_the_machine_is_checked_and_the_remotion_files_are_unknown(self):
        """VK-111, TASK-024: no repository: all 11 rows, exit 0, `ENV-8` to `ENV-10` are `INFO` saying to pass `--repo`; the probe got no repository."""
        code, out, seen = self.run_doctor()
        rows = {r["id"]: r for r in out["rows"]}
        self.assertEqual((code, len(rows), seen), (0, 11, [None]))
        self.assertEqual({rows[f"ENV-{n}"]["verdict"] for n in (8, 9, 10)}, {"INFO"})
        self.assertIn("--repo", rows["ENV-9"]["value"])
        self.assertEqual(rows["ENV-4"]["verdict"], "PASS")

    def test_a_project_outside_a_repository_is_still_an_error(self):
        """VK-111, TASK-024: `--project` needs the repository of its niche pack: a reported error, no rows."""
        code, out, _ = self.run_doctor(project=Path("somewhere"))
        self.assertEqual((code, out["status"], out["rows"]), (1, "error", []))
        self.assertIn("--repo", out["error"]["fix"])


class TestMotionDepsInVideoCheck(unittest.TestCase):
    def _check(self, tmp: Path, scenes: dict | str, missing: list[str]):
        folder = make(tmp)
        (folder / "scenes.json").write_text(scenes if isinstance(scenes, str) else json.dumps(scenes), encoding="utf-8")
        reporter = JsonReporter()
        env = NS(motion_ready=lambda: missing)
        command = StandardCheckCommand(JsonProjectLoader(tmp), JsonNichePackLoader(tmp), SystemClock(), reporter, repo_finder=lambda p: tmp, environment_factory=lambda repo: env)
        with contextlib.redirect_stderr(io.StringIO()):
            code = command.run(CheckOptions(folder=folder, repo=tmp))
        return code, [f for f in reporter.envelope("video-check", code)["findings"] if f["code"] == "CHECK-MOTION-DEPS"]

    def test_a_scene_file_with_motions_and_no_remotion_is_an_error_with_a_fix(self):
        """VK-111: `motions` declared and the Remotion part not ready: `CHECK-MOTION-DEPS`, severity `error`, `fix` `npm install`; `video-check` no longer says `complete`."""
        with tempfile.TemporaryDirectory() as tmp:
            code, found = self._check(Path(tmp), {"pictures": {}, "motions": {"VA-9": {"component": "HistoricalMap", "props": {}}}, "scenes": []}, ["Remotion node_modules: missing: run `npm install`"])
        self.assertEqual(code, 1)
        (f,) = found
        self.assertEqual(f["severity"], "error")
        self.assertIn("npm install", f["fix"])
        self.assertIn("node_modules", f["message"])

    def test_no_finding_when_remotion_is_ready_or_the_scene_file_has_no_motions(self):
        """VK-111: the negative cases: Remotion ready, and no `motions` key (the Remotion part is not asked)."""
        motions = {"pictures": {}, "motions": {"VA-9": {"component": "HistoricalMap"}}, "scenes": []}
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(self._check(Path(tmp), motions, [])[1], [])
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(self._check(Path(tmp), {"pictures": {}, "scenes": []}, ["Node.js missing"])[1], [])
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(self._check(Path(tmp), "{not json", ["Node.js missing"])[1], [])


if __name__ == "__main__":
    unittest.main()
