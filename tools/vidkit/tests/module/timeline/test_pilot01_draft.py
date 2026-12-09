"""Module test: the Pilot 01 long EN draft and the schema example give no issue with real file lengths (EPIC-041D, VK-165, CR-4)."""
import json
import unittest
from pathlib import Path

from tests.fakes.timeline import DEFAULTS, FakeKeyCatalogue
from vidkit.timeline import EditTable, GeometryEditChecker, GraphEditResolver, JsonEditParser, RatioFrameFitter

ROOT = Path(__file__).resolve().parents[3]
EXAMPLE = ROOT / "docs/schema/examples/timeline.pilot01-excerpt.json"
# A frozen copy of the draft of 2026-12-04 (commit 1228441): the live `timeline.json` of Pilot 01 has moved on (more clips, new pictures) and is not this test's subject.
PILOT = ROOT / "tests/fixtures/timeline.pilot01-draft-2026-12-04.json"
FRAME = (1920, 1080)

# Seconds of the audio files the draft points at, measured with ffprobe on 2026-12-04 (the test does not call ffprobe), by clip id.
FILE_SECONDS = {
    "T01a": 2.592, "T01b": 1.68, "T02": 6.816, "T03": 3.648, "T04": 2.64, "T05": 4.272, "T06": 5.064, "T07": 3.816, "T08": 4.68, "T09": 3.84,
    "T10": 4.248, "T11": 3.792, "T12": 4.992, "T13": 2.448, "T14": 2.448, "T15": 2.088, "T18": 4.272, "R01": 1.536, "T19": 2.544, "R02": 1.752,
    "T20": 1.296, "R03": 3.912, "T21": 2.832, "R04": 1.2, "T22": 4.008, "R05": 1.344, "T16": 3.096, "T17": 3.96, "T23": 2.496, "T24": 1.56,
    "T25": 1.056, "FX1": 3.12, "FX2": 1.8, "FX3": 3.24, "FX4": 2.904, "M1": 30.041, "M2": 30.041, "M3": 30.041, "AMB1": 10.92, "AMB2": 10.92,
    "AMB3": 10.92, "AMB4": 15.504, "END": 30.041,
}
# Pixels of the 16 pictures of the draft (all 1024 x 576), measured on 2026-12-04.
PICTURE_SIZES = {name: (1024, 576) for name in ("MF-01", "MF-01B", "MF-02", "MF-03A", "MF-03B", "MF-04", "MF-04B", "MF-05", "MF-05A", "MF-06", "MF-07", "MF-08A", "MF-08B", "MF-09", "MF-10", "MF-11")}


def issues_of(path, lengths, sizes):
    spec = JsonEditParser().parse(json.loads(path.read_text(encoding="utf-8")), path.name, FakeKeyCatalogue())
    placed = GraphEditResolver().resolve(spec, lengths)
    return spec, placed, GeometryEditChecker(RatioFrameFitter(), FRAME).check(spec, placed, lengths, sizes, DEFAULTS)


class TestPilot01Draft(unittest.TestCase):
    def test_pilot01_draft_has_no_issue_with_real_file_lengths(self):
        """VK-165, CR-4: the 75-clip draft of the long EN cut passes every rule TL-01..TL-14 with the measured lengths."""
        spec, placed, issues = issues_of(PILOT, FILE_SECONDS, PICTURE_SIZES)
        self.assertEqual([(i.code, i.pointer, i.message) for i in issues], [])
        self.assertEqual(len(placed), 75)

    def test_pilot01_example_has_no_issue(self):
        """VK-165, CR-4: the schema example (two lines, two pictures, one bed) passes every rule."""
        lengths = {"T01a": 2.592, "T02": 6.816, "S1": 3.12, "M1": 30.041}
        spec, placed, issues = issues_of(EXAMPLE, lengths, {"MF-01": (1024, 576), "MF-02": (1024, 576)})
        self.assertEqual([(i.code, i.pointer) for i in issues], [])

    def test_pilot01_draft_table_lists_every_clip(self):
        """VK-169: the table of the draft has a row for each of its 75 clips and ends at the video length."""
        spec, placed, issues = issues_of(PILOT, FILE_SECONDS, PICTURE_SIZES)
        data = EditTable().data(spec, placed, FILE_SECONDS, issues)
        self.assertEqual(len(data["clips"]), 75)
        self.assertEqual(data["issues"], [])
        self.assertEqual(data["seconds"], round(max(p.end for p in placed if p.clip.startswith("V") or p.clip == "END"), 3))
