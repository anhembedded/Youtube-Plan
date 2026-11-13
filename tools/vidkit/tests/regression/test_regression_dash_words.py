import unittest

from vidkit.audio import Cue, SceneSpan, WordSceneAligner


class TestDashWords(unittest.TestCase):
    TEXT = "At Mathura we meet the historical Buddha, with elongated earlobes and a coiled topknot—the Great Awakened One without a crown."

    def test_regression_a_long_dash_between_words_does_not_hide_the_phrase_before_it(self):
        """Video 06, English cut, 2026-11-13 (VK-48, VK-24): `coiled topknot—the` was one word, so the cue `coiled topknot` of the scene file was "not in the scene text" and the
        English video could not be built; a long dash now separates words on both sides (script and subtitles), so the phrase is found at the second its first word is said and
        the subtitle words still match the script word for word."""
        cues = [Cue(0.0, 3.0, "At Mathura we meet the historical Buddha, with"), Cue(3.0, 6.0, "elongated earlobes and a coiled topknot—the"), Cue(6.0, 8.0, "Great Awakened One without a crown.")]
        aligner = WordSceneAligner()
        spans = aligner.align([("SC-2", self.TEXT)], cues)
        self.assertEqual(len(spans), 1)
        found = aligner.time_of("coiled topknot", self.TEXT, SceneSpan("SC-2", 0.0, 8.0), cues)
        self.assertAlmostEqual(found, 3.0 + 3.0 * 4 / 7)          # `coiled` is the fifth of the seven words of the second cue (the dash splits `topknot` and `the`)

if __name__ == "__main__":
    unittest.main()
