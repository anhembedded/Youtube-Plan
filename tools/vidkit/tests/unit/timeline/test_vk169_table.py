"""Unit tests for the table of the timeline as worked out (VK-169, EPIC-041D)."""
import json
import unittest

from tests.fakes.timeline import parse, timeline, video
from vidkit.timeline import EditIssue, EditTable, GraphEditResolver


def table_of(data, lengths):
    spec = parse(data)
    return spec, GraphEditResolver().resolve(spec, lengths)


DATA = timeline([video("A", duration=2.0), video("B", duration=1.5)], v=("voice", [{"id": "T1", "audio": "a.mp3", "start": 0.25}, {"id": "T2", "audio": "b.mp3", "start": {"after": "T1", "plus": 0.5}}]))
LENGTHS = {"T1": 1.0, "T2": 1.25}


class TestVk169Table(unittest.TestCase):
    def test_vk169_table_lists_every_clip_with_seconds(self):
        """VK-169: one row per clip with track, id, start, end and the seconds of its source file; the text has every clip and the video length."""
        spec, placed = table_of(DATA, LENGTHS)
        rows = EditTable().rows(spec, placed, LENGTHS)
        self.assertEqual(rows, (("video", "A", 0.0, 2.0, None), ("video", "B", 2.0, 3.5, None), ("v", "T1", 0.25, 1.25, 1.0), ("v", "T2", 1.75, 3.0, 1.25)))
        text = EditTable().text(spec, placed, LENGTHS, ())
        for cid in ("A", "B", "T1", "T2"):
            self.assertIn(cid, text)
        self.assertIn("video: 3.500 s, 4 clips, 0 issues", text)
        self.assertIn("1.750", text)

    def test_vk169_table_ends_with_the_issues_and_their_fix(self):
        """VK-169: an issue is one line with its code, pointer, message and fix."""
        spec, placed = table_of(DATA, LENGTHS)
        issue = EditIssue("TL-01", "voice clip T2 starts too early", "/tracks/1/clips/1/start", "move it")
        text = EditTable().text(spec, placed, LENGTHS, (issue,))
        self.assertTrue(text.splitlines()[-1].startswith("TL-01 /tracks/1/clips/1/start:"))
        self.assertIn("fix: move it", text)

    def test_vk169_json_output_matches_text(self):
        """VK-169: the plain data has the same clips, seconds and issues as the text, and is JSON-able."""
        spec, placed = table_of(DATA, LENGTHS)
        issue = EditIssue("TL-02", "gap", "/tracks/0/clips/1/start", "stretch A")
        data = EditTable().data(spec, placed, LENGTHS, (issue,))
        json.dumps(data)
        text = EditTable().text(spec, placed, LENGTHS, (issue,))
        self.assertEqual(data["seconds"], 3.5)
        self.assertEqual([c["clip"] for c in data["clips"]], ["A", "B", "T1", "T2"])
        for clip in data["clips"]:
            self.assertIn(f"{clip['start']:.3f}", text)
            self.assertIn(f"{clip['end']:.3f}", text)
        self.assertEqual(data["issues"], [{"code": "TL-02", "pointer": "/tracks/0/clips/1/start", "message": "gap", "fix": "stretch A"}])
        self.assertIn("TL-02 /tracks/0/clips/1/start: gap - fix: stretch A", text)
