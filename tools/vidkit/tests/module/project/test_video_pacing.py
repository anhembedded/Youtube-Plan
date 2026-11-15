import argparse
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from tests.module.project.test_video_builder import make_project, scenes_file
from vidkit.audio import PacingRules
from vidkit.project import NichePack
from vidkit.project.impl.video_pacing_cli import pacing_report, print_pacing

SCRIPT = "## 2. Scenes\n| SC-1 | 0 | One two three four. [nghỉ vừa] |\n| SC-2 | 1 | Five six seven eight. |\n"
SRT = "1\n00:00:00,000 --> 00:00:04,000\nOne two three four\n\n2\n00:00:04,300 --> 00:00:08,000\nFive six seven eight\n"


class TestVideoPacing(unittest.TestCase):
    def make(self, tmp, pack):
        project = make_project(Path(tmp), scenes_file())
        project.script.write_text(SCRIPT, encoding="utf-8")
        project.subtitles.write_text(SRT, encoding="utf-8")
        return pacing_report(project, pack)

    def test_the_marks_of_the_script_are_checked_against_the_gaps_of_the_subtitles_with_the_rules_of_the_pack(self):
        """VK-65: a `[nghỉ vừa]` after sentence 1 with a 0.3 s gap before sentence 2 is a PACE-SHORT under the default rules (0.8 to 1.6 s); a niche that sets `medium` to 0.2 to 1 s has no finding;
        the report has one line of numbers for each scene."""
        with tempfile.TemporaryDirectory() as tmp:
            found = self.make(tmp, NichePack("N"))
            self.assertEqual([f.code for f in found.findings], ["PACE-SHORT"])
            self.assertEqual([s.scene for s in found.stats], ["SC-1", "SC-2"])
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(self.make(tmp, NichePack("N", pacing=PacingRules(medium=(0.2, 1.0)))).findings, ())

    def test_the_report_is_printed_with_a_flag_line_for_each_finding(self):
        """VK-65: the printed report has the table of scenes, one `FLAG` line for each finding and a closing count."""
        with tempfile.TemporaryDirectory() as tmp:
            report = self.make(tmp, NichePack("N"))
        out = StringIO()
        with redirect_stdout(out):
            print_pacing(report)
        text = out.getvalue()
        self.assertIn("SC-1", text)
        self.assertIn("FLAG PACE-SHORT SC-1", text)
        self.assertIn("PACING: 1 finding(s)", text)


if __name__ == "__main__":
    unittest.main()
