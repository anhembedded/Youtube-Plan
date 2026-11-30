import unittest
from pathlib import Path

from vidkit.core import VidkitError
from vidkit.project import CompositionDeliveryPolicy, VideoProject

P = CompositionDeliveryPolicy()


def project(width, height, lang="en", speech=True):
    r = Path("/r")
    return VideoProject("VP-001", "v", "N", lang, width, height, 30, r, r, r, r, r, r, None, r, speech=speech)


class TestDeliveryPolicy(unittest.TestCase):
    def test_a_wide_frame_is_long_and_a_tall_one_short(self):
        """VK-104: long: nothing burned, track on; short: burned, track off."""
        long_, short = P.plan(project(1920, 1080)), P.plan(project(1080, 1920, "vi"))
        self.assertEqual((long_.speech, long_.burned, long_.track_default, long_.language, long_.title), (True, False, True, "eng", "English"))
        self.assertEqual((short.burned, short.track_default, short.language, short.title), (True, False, "vie", "Ti\u1ebfng Vi\u1ec7t"))

    def test_a_square_frame_and_an_unknown_language_are_errors_that_say_how_to_fix_them(self):
        """VK-104"""
        for bad in (project(90, 90), project(90, 90, speech=False), project(160, 90, "fr")):
            with self.assertRaises(VidkitError) as caught:
                P.plan(bad)
            self.assertTrue(caught.exception.fix)

    def test_without_speech_nothing_is_burned_and_no_language_is_needed(self):
        """VK-104"""
        plan = P.plan(project(90, 160, "fr", speech=False))
        self.assertEqual((plan.speech, plan.burned, plan.track_default, plan.language), (False, False, False, ""))

    def test_the_name_of_the_delivery_file_follows_the_format_and_the_suffix(self):
        """VK-104: a short video's file name keeps a player from loading it by itself."""
        self.assertEqual(P.srt_name("v", "", P.plan(project(160, 90))), "v.srt")
        self.assertEqual(P.srt_name("v", "_draft", P.plan(project(90, 160))), "v_draft_CC_youtube.srt")
