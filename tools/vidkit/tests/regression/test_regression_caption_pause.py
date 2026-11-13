import unittest

from vidkit.audio import CharShareCaptionSplitter, Pause

SENTENCE = "Nhưng có một chi tiết rất lạ: Ngài đội bảo quan và mang nhiều trang sức quý, trông giống một vị Pháp vương hơn là một sa môn khổ hạnh."


class TestCaptionInPause(unittest.TestCase):
    def test_regression_a_caption_does_not_show_during_the_pause_before_its_words(self):
        """Video 06, 2026-11-13 (VK-48, VK-61; owner: the subtitles are off): the sentence was cut into captions by the share of its characters alone, so the caption "Ngài đội
        bảo quan..." came up at 7.78 s while the voice was silent until 8.18 s (a pause after the colon); it now begins where the voice speaks again, and a sentence with no
        pause is cut exactly as before."""
        pause = Pause(7.69, 8.18)
        cues = CharShareCaptionSplitter().split(SENTENCE, 6.03, 14.9, [pause])
        self.assertEqual(cues[0].text, "Nhưng có một chi tiết rất lạ:")
        self.assertAlmostEqual(cues[1].start, 8.18)
        self.assertAlmostEqual(cues[0].end, cues[1].start)
        self.assertEqual((cues[0].start, cues[-1].end), (6.03, 14.9))
        before = CharShareCaptionSplitter().split(SENTENCE, 6.03, 14.9)
        self.assertEqual([c.text for c in before], [c.text for c in cues])


if __name__ == "__main__":
    unittest.main()
