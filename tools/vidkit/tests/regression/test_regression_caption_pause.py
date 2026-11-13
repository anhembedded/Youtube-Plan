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

    def test_regression_pauses_close_together_never_leave_a_caption_with_no_time(self):
        """Independent review of video 06 groups V and W, 2026-11-13 (VK-48, VK-61): with three pauses close together two caption boundaries both moved to the end of the same
        pause and a caption got 0 seconds (the words never showed); in 20,000 random cases 35% did. A boundary that cannot move without leaving a neighbour under 0.2 s keeps
        the place the speech share gives it, and the captions still cover the sentence from start to end without a gap."""
        sentence = "Look closely at the handle, then follow the long blade down to its tip, slowly and carefully, and look again at the base of it all, today."
        crowded = [Pause(1.1485, 2.5105), Pause(2.9347, 5.2066), Pause(5.6912, 6.9552)]
        cues = CharShareCaptionSplitter().split(sentence, 0.0, 9.0, crowded)
        self.assertEqual(len(cues), 4)
        self.assertTrue(all(c.end - c.start >= 0.2 - 1e-9 for c in cues), [(c.start, c.end) for c in cues])
        self.assertEqual((cues[0].start, cues[-1].end), (0.0, 9.0))
        self.assertTrue(all(abs(a.end - b.start) < 1e-9 for a, b in zip(cues, cues[1:])))


if __name__ == "__main__":
    unittest.main()
