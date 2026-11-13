import unittest

from vidkit.audio import AbbreviationSentenceSplitter, AudioError, CharShareCaptionSplitter, Pause, PausePlan, PauseSentenceTimer, Pauses

SPLIT = AbbreviationSentenceSplitter()


class TestSentences(unittest.TestCase):
    def test_a_sentence_ends_at_a_stop_before_a_capital_a_digit_or_a_quote(self):
        """VK-24: `.`, `?` and `!` end a sentence when the next word starts with a capital, a digit or a quote, and not before a lower-case word."""
        self.assertEqual(SPLIT.split("It came. Did it? Yes! 2,000 years. \"Look\" he said."), ["It came.", "Did it?", "Yes!", "2,000 years.", "\"Look\" he said."])
        self.assertEqual(SPLIT.split("About 5 cm. long, they say."), ["About 5 cm. long, they say."])

    def test_abbreviations_and_initials_do_not_end_a_sentence_and_the_list_is_a_parameter(self):
        """VK-24 (D-076): `Dr.`, `ca.` and a single initial such as `A.` stay inside the sentence; a language with its own abbreviations passes them."""
        self.assertEqual(SPLIT.split("Dr. Who met A. Lincoln ca. 1860. Then left."), ["Dr. Who met A. Lincoln ca. 1860.", "Then left."])
        self.assertEqual(AbbreviationSentenceSplitter(("Tp.",)).split("Tp. Hue dep. Rat dep."), ["Tp. Hue dep.", "Rat dep."])
        self.assertEqual(AbbreviationSentenceSplitter(()).split("Dr. Who."), ["Dr.", "Who."])

    def test_a_closing_quote_after_the_stop_ends_the_sentence_and_no_word_is_lost(self):
        """VK-24: `said "No." then` ends at the quote even before a lower-case word; curly quotes are straightened; joining the sentences gives the words back."""
        text = "He said “No.” then left. Fine."
        out = SPLIT.split(text)
        self.assertEqual(out, ["He said \"No.\"", "then left.", "Fine."])
        self.assertEqual(" ".join(out).split(), text.replace("“", "\"").replace("”", "\"").split())
        self.assertEqual(SPLIT.split(""), [])


class TestCaptions(unittest.TestCase):
    def test_captions_cover_the_sentence_without_gap_and_keep_every_word(self):
        """VK-24 (TX-2): a 70-character sentence over 6 s is cut into captions of at most 44 characters that start where the sentence starts, end where it ends,
        touch each other and hold all the words once."""
        sentence = "Look at the handle and then follow the long blade down to its tip."
        cues = CharShareCaptionSplitter().split(sentence, 10.0, 16.0)
        self.assertEqual((cues[0].start, cues[-1].end), (10.0, 16.0))
        self.assertTrue(all(abs(a.end - b.start) < 1e-9 for a, b in zip(cues, cues[1:])))
        self.assertEqual(" ".join(c.text for c in cues), sentence)
        self.assertTrue(all(len(c.text) <= 44 for c in cues))
        self.assertGreaterEqual(len(cues), 2)

    def test_a_caption_ends_early_at_punctuation_once_long_enough(self):
        """VK-24: after 20 characters a word that ends with a comma closes the caption; before 20 it does not."""
        two = CharShareCaptionSplitter().split("Look closely at the handle, not the blade at all today.", 0.0, 6.0)
        self.assertEqual(two[0].text, "Look closely at the handle,")
        one = CharShareCaptionSplitter().split("Look up, not down at all.", 0.0, 6.0)
        self.assertEqual(len(one), 1)

    def test_a_caption_that_would_flash_is_merged_into_its_neighbour(self):
        """VK-24 (TX-3): in 1.5 s a tail of a few words would show under 0.8 s, so the sentence stays one caption."""
        cues = CharShareCaptionSplitter().split("Look at the handle, now.", 0.0, 1.5)
        self.assertEqual([c.text for c in cues], ["Look at the handle, now."])
        self.assertGreaterEqual(min(c.end - c.start for c in CharShareCaptionSplitter().split("A long enough sentence, with a short ending. Yes.", 0.0, 9.0)), 0.8)


class TestCaptionsAndPauses(unittest.TestCase):
    SENTENCE = "Look closely at the handle, then follow the long blade down to its tip, slowly."

    def test_a_boundary_in_a_pause_moves_to_where_the_voice_speaks_again(self):
        """VK-61: with a pause of 0.5 s after the first comma the second caption starts at the end of the pause, touching the first, and the first and last seconds of the
        sentence stay where they were."""
        cues = CharShareCaptionSplitter().split(self.SENTENCE, 0.0, 9.0, [Pause(2.4, 2.9)])
        self.assertEqual(cues[0].text, "Look closely at the handle,")
        self.assertAlmostEqual(cues[1].start, 2.9)
        self.assertAlmostEqual(cues[0].end, cues[1].start)
        self.assertEqual((cues[0].start, cues[-1].end), (0.0, 9.0))
        self.assertTrue(all(abs(a.end - b.start) < 1e-9 for a, b in zip(cues, cues[1:])))

    def test_the_time_of_the_sentence_is_shared_over_the_speech_not_the_pauses(self):
        """VK-61: a pause of 1.5 s inside a 9 s sentence leaves 7.5 s of speech to share by characters, so each caption after it ends later than the old even share would
        end it, and none ends inside the pause."""
        plain = CharShareCaptionSplitter().split(self.SENTENCE, 0.0, 9.0)
        paused = CharShareCaptionSplitter().split(self.SENTENCE, 0.0, 9.0, [Pause(0.5, 2.0)])
        self.assertEqual([c.text for c in plain], [c.text for c in paused])
        self.assertTrue(all(not 0.5 < c.end < 2.0 for c in paused))
        self.assertAlmostEqual(plain[0].end, 3.156, places=3)       # 27 of 78 characters of the whole 9 s
        self.assertAlmostEqual(paused[0].end, 4.130, places=3)      # 27 of 78 characters of the 7.5 s of speech, plus the 1.5 s pause before it

    def test_a_pause_far_from_every_boundary_changes_no_start(self):
        """VK-61: a pause in the middle of a caption (more than `reach` from a boundary) moves nothing to its end: the boundary stays where the speech share puts it."""
        cues = CharShareCaptionSplitter().split(self.SENTENCE, 0.0, 9.0, [Pause(1.0, 1.3)])
        self.assertTrue(all(not 1.0 <= c.start <= 1.3 for c in cues[1:]))
        self.assertLess(cues[1].start, 3.5)

    def test_pauses_outside_the_sentence_are_ignored(self):
        """VK-61: pauses at or beyond the ends of the sentence (the silence around it) do not change the captions."""
        plain = CharShareCaptionSplitter().split(self.SENTENCE, 1.0, 9.0)
        around = CharShareCaptionSplitter().split(self.SENTENCE, 1.0, 9.0, [Pause(0.0, 1.0), Pause(9.0, 9.6)])
        self.assertEqual([(c.start, c.end, c.text) for c in plain], [(c.start, c.end, c.text) for c in around])


class TestPauseTimer(unittest.TestCase):
    def pauses(self, gaps, total):
        return Pauses(tuple(Pause(a, b) for a, b in gaps), total)

    def test_each_sentence_end_is_the_pause_nearest_to_where_its_words_predict(self):
        """VK-24: three equal sentences over speech from 0.2 s to 9.2 s, with a pause near 3.2 s and 6.2 s and a false short pause at 1.5 s: the ends are the real
        pauses, and the spans run from the start of the speech to the start of the closing silence."""
        gaps = [(0.0, 0.2), (1.5, 1.7), (3.0, 3.4), (6.0, 6.4), (9.2, 10.0)]
        spans = PauseSentenceTimer().time(["aaaaaaaaa", "bbbbbbbbb", "ccccccccc"], self.pauses(gaps, 10.0))
        self.assertEqual(spans, [(0.2, 3.0), (3.4, 6.0), (6.4, 9.2)])

    def test_too_few_pauses_or_sentences_is_an_error_with_a_fix(self):
        """VK-24: two pauses for four sentences, and one sentence alone, are AudioErrors that say what to change."""
        with self.assertRaises(AudioError) as few:
            PauseSentenceTimer().time(["a", "b", "c", "d"], self.pauses([(2.0, 2.5), (5.0, 5.5)], 8.0))
        self.assertIn("2 pauses for 4 sentences", str(few.exception))
        self.assertIn("fix:", str(few.exception))
        with self.assertRaises(AudioError):
            PauseSentenceTimer().time(["only one"], self.pauses([], 3.0))

    def test_without_a_leading_or_closing_silence_the_speech_fills_the_file(self):
        """VK-24: a file that starts and ends with speech gives spans from 0 to its length."""
        spans = PauseSentenceTimer().time(["aaaa", "bbbb"], self.pauses([(2.0, 2.4)], 5.0))
        self.assertEqual(spans, [(0.0, 2.0), (2.4, 5.0)])


class TestPausePlan(unittest.TestCase):
    def test_a_negative_pause_is_refused(self):
        """A pause plan with a pause below zero cannot be built (the plan of VK-21 is checked at construction)."""
        with self.assertRaises(ValueError):
            PausePlan(sentence_gap=-0.1)
        self.assertEqual(PausePlan(drop=frozenset({2})).drop, frozenset({2}))


class TestMusicBed(unittest.TestCase):
    def test_the_bed_gain_puts_it_below_the_voice_whatever_the_file_level(self):
        """VK-23: with the voice at -19 dB mean and a bed file at -17 dB, a bed 28 dB below the voice has a gain of -30 dB (so it lands at -47 dB); the cue starts at 0 s
        and loops."""
        from pathlib import Path
        from vidkit.audio import BelowVoiceBedPlanner
        cue = BelowVoiceBedPlanner().cue(Path("bed.mp3"), -19.0, -17.0, 28.0)
        self.assertEqual((cue.gain_db, cue.start, cue.loop), (-30.0, 0.0, True))
        self.assertEqual(BelowVoiceBedPlanner().cue(Path("b.mp3"), -19.0, -29.0).gain_db, -18.0)

    def test_a_level_outside_the_range_is_refused_with_the_range_in_the_message_and_the_range_is_a_parameter(self):
        """VK-23 (CH-11): 25 and 31 dB are refused (the edges 26 and 30 are allowed); a niche with a different range passes its own."""
        from pathlib import Path
        from vidkit.audio import BelowVoiceBedPlanner
        planner = BelowVoiceBedPlanner()
        for below, ok in ((25.9, False), (26.0, True), (30.0, True), (30.1, False)):
            if ok:
                planner.cue(Path("b.mp3"), -19.0, -17.0, below)
            else:
                with self.assertRaises(AudioError) as cm:
                    planner.cue(Path("b.mp3"), -19.0, -17.0, below)
                self.assertIn("26 to 30", str(cm.exception))
        self.assertEqual(BelowVoiceBedPlanner(10.0, 12.0).cue(Path("b.mp3"), -19.0, -17.0, 11.0).gain_db, -13.0)
        with self.assertRaises(ValueError):
            BelowVoiceBedPlanner(30.0, 26.0)


class TestReviewFindings(unittest.TestCase):
    """Defects and gaps found by the independent review of tasks S and T (D-070, 2026-11-12)."""

    def test_regression_lower_case_no_is_a_word_not_an_abbreviation(self):
        """Review of S and T (2026-11-12): `The answer is no. Nobody came.` is two sentences (the lower-case `no.` was taken for `No.` and the two were joined); `No.` with
        a capital still is an abbreviation, as in the old tool."""
        self.assertEqual(SPLIT.split("The answer is no. Nobody came."), ["The answer is no.", "Nobody came."])
        self.assertEqual(SPLIT.split("See No. 5 now. Then go."), ["See No. 5 now.", "Then go."])
        self.assertEqual(SPLIT.split("It was ca. 500. Then it ended."), ["It was ca. 500.", "Then it ended."])

    def test_a_longer_pause_wins_between_two_that_are_equally_near(self):
        """VK-24: two candidate pauses at the same distance from where the words say the sentence ends: the longer one is chosen (the reward for long pauses)."""
        pauses = Pauses((Pause(0.0, 0.2), Pause(2.5, 2.6), Pause(3.5, 4.1), Pause(9.0, 10.0)), 10.0)
        spans = PauseSentenceTimer().time(["a" * 30, "b" * 30], pauses)
        self.assertEqual(spans[0][1], 3.5)

    def test_short_captions_are_merged_into_a_neighbour_when_the_two_fit_the_limit(self):
        """VK-24 (TX-3): a last caption that would show under 0.8 s is merged with the caption before it when the two are at most 68 characters; they are not merged when
        a lower cap forbids it (the cap is a parameter and the rebalanced pair is used instead or the merge refused)."""
        text = "Look closely at the handle, now see."
        self.assertEqual(len(CharShareCaptionSplitter().split(text, 0.0, 2.0)), 1)
        rebalanced = CharShareCaptionSplitter(merge_max=10).split(text, 0.0, 2.0)
        self.assertEqual(len(rebalanced), 2)
        self.assertGreaterEqual(min(c.end - c.start for c in rebalanced), 0.8)
        self.assertEqual(" ".join(c.text for c in rebalanced), text)

    def test_nan_levels_of_the_bed_are_refused(self):
        """VK-23: a level that is not a number is an AudioError, not a silent NaN gain."""
        from pathlib import Path
        from vidkit.audio import BelowVoiceBedPlanner
        with self.assertRaises(AudioError):
            BelowVoiceBedPlanner().cue(Path("b.mp3"), float("nan"), -17.0)
