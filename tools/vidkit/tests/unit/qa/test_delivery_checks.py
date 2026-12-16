import unittest
from pathlib import Path

from vidkit.core import DeliveryPlan, MediaFacts, SubtitleStreamFacts, VidkitError
from vidkit.qa import DeliveryChecks, SubtitleExtractor, SubtitleLine

LONG = DeliveryPlan(True, False, True, "eng", "English")
SHORT = DeliveryPlan(True, True, False, "vie", "Ti\u1ebfng Vi\u1ec7t")
SILENT = DeliveryPlan(False, False, False, "", "")
WORDS = [SubtitleLine(0.0, 1.0, ("a", "b"))]
GOOD = SubtitleStreamFacts("subrip", "eng", True, False)


class Fixed(SubtitleExtractor):
    def __init__(self, lines=None):
        self.lines = WORDS if lines is None else lines

    def extract(self, video):
        if self.lines == "broken":
            raise VidkitError("cannot read", file=str(video))
        return self.lines


def facts(*tracks, container="matroska,webm"):
    return MediaFacts(160, 90, 30.0, 1.0, 1, 1, container, tracks)


def verdicts(plan, f, lines=None, expected=WORDS):
    return {r.id: r.verdict for r in DeliveryChecks(Fixed(lines)).rows(Path("a.mkv"), f, plan, expected)}


class TestDeliveryChecks(unittest.TestCase):
    def test_a_right_delivery_passes_what_is_measured_and_leaves_the_rest_to_a_person(self):
        """VK-105: DL-4, DL-5 and VO-1 are never PASS."""
        self.assertEqual(verdicts(LONG, facts(GOOD)), {"DL-1": "PASS", "DL-2": "PASS", "DL-3": "PASS", "DL-4": "REVIEW", "DL-5": "REVIEW", "VO-1": "REVIEW"})

    def test_the_container_and_every_property_of_the_track_can_fail(self):
        """VK-105"""
        self.assertEqual(verdicts(LONG, facts(GOOD, container="mov,mp4"))["DL-1"], "FLAG")
        wrong = (SubtitleStreamFacts("ass", "eng", True, False), SubtitleStreamFacts("subrip", "vie", True, False),
                 SubtitleStreamFacts("subrip", "eng", False, False), SubtitleStreamFacts("subrip", "eng", True, True))
        for track in wrong:
            self.assertEqual(verdicts(LONG, facts(track))["DL-2"], "FLAG", track)
        self.assertEqual(verdicts(LONG, facts(GOOD, GOOD))["DL-2"], "FLAG")
        self.assertEqual(verdicts(LONG, facts())["DL-2"], "FLAG")

    def test_a_track_that_differs_from_the_delivery_file_fails(self):
        """VK-105"""
        for lines in ([SubtitleLine(0.0, 1.0, ("a", "c"))], [SubtitleLine(0.0, 1.001, ("a", "b"))], [], "broken"):
            self.assertEqual(verdicts(LONG, facts(GOOD), lines)["DL-3"], "FLAG", lines)

    def test_without_speech_there_is_no_track_and_nothing_to_listen_to(self):
        """VK-105"""
        self.assertEqual(verdicts(SILENT, facts(), expected=None), {"DL-1": "PASS", "DL-2": "PASS", "DL-3": "INFO", "DL-4": "INFO", "DL-5": "INFO", "VO-1": "INFO"})
        self.assertEqual(verdicts(SILENT, facts(GOOD), expected=None)["DL-2"], "FLAG")

    def test_without_a_plan_only_the_container_is_checked(self):
        """VK-105"""
        self.assertEqual(list(verdicts(None, facts(GOOD))), ["DL-1"])

    def test_a_burned_short_forbids_an_embedded_track_and_skips_track_extraction(self):
        """VK-105: burned-in shorts embed 0 subtitle streams so players cannot render double captions."""
        self.assertEqual(verdicts(SHORT, facts()), {"DL-1": "PASS", "DL-2": "PASS", "DL-3": "INFO", "DL-4": "REVIEW", "DL-5": "REVIEW", "VO-1": "REVIEW"})
        self.assertEqual(verdicts(SHORT, facts(SubtitleStreamFacts("subrip", "vie", False, False)))["DL-2"], "FLAG")
