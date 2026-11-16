import tempfile
import unittest
from pathlib import Path

from tests.fakes.doubles import CopyDecoder, FakePauseDetector
from tests.fakes.voices import RATE, rms, seconds_of, write_voice
from vidkit.audio import (AbbreviationSentenceSplitter, AudioError, CharShareCaptionSplitter, PausePlan, PauseSentenceTimer, PauseVoiceTimeline, VoiceSubtitleMaker,
                          WavVoiceRetimer)

SCENES = [("SC-1", "First one here. Second one here."), ("SC-2", "Third one now."), ("SC-3", "Closing line.")]
LENGTHS = [(1.0, 9000), (1.0, 12000), (1.0, 15000), (0.8, 20000)]


def timeline(detector):
    return PauseVoiceTimeline(AbbreviationSentenceSplitter(), PauseSentenceTimer(), detector)


def voice_and_detector(tmp: Path):
    spans = write_voice(tmp / "v.wav", LENGTHS)
    total = seconds_of(tmp / "v.wav")
    gaps = [(0.0, spans[0][0])] + [(spans[i][1], spans[i + 1][0]) for i in range(3)] + [(spans[3][1], total)]
    return tmp / "v.wav", FakePauseDetector(gaps, total), spans


class TestPausesInsideSentences(unittest.TestCase):
    def test_a_span_carries_the_pauses_inside_it_and_the_captions_start_after_them(self):
        """VK-61: the pauses the detector finds inside a sentence (a colon the voice stops at) go with its span, and the subtitles made from them start the caption after the
        pause when the voice speaks again, not when the first caption ends."""
        scenes = [("SC-1", "Look closely at the handle: then follow the long blade down to its tip."), ("SC-2", "Closing line.")]
        detector = FakePauseDetector([(0.0, 0.5), (4.0, 4.6), (8.0, 9.0), (11.0, 11.5)], 11.5)
        spans = timeline(detector).spans(scenes, Path("v.wav"))
        self.assertEqual([(g.start, g.end) for g in spans[0].pauses], [(4.0, 4.6)])
        self.assertEqual(spans[1].pauses, ())
        cues = VoiceSubtitleMaker(timeline(detector), CharShareCaptionSplitter()).make(scenes, Path("v.wav")).cues
        self.assertEqual(cues[0].text, "Look closely at the handle:")
        self.assertAlmostEqual(cues[1].start, 4.6)


class TestTimelineAndSubtitles(unittest.TestCase):
    def test_sentences_of_every_scene_are_placed_on_the_pauses_of_the_voice(self):
        """VK-24: four sentences of three scenes get the four tone spans of a synthetic voice, in order and with their scene names; the detector is asked with the
        thresholds of the old tool (-35 dB, 0.18 s)."""
        with tempfile.TemporaryDirectory() as tmp:
            path, detector, spans = voice_and_detector(Path(tmp))
            got = timeline(detector).spans(SCENES, path)
        self.assertEqual([(s.scene, s.text) for s in got], [("SC-1", "First one here."), ("SC-1", "Second one here."), ("SC-2", "Third one now."), ("SC-3", "Closing line.")])
        for span, (a, b) in zip(got, spans):
            self.assertAlmostEqual(span.start, a, places=3)
            self.assertAlmostEqual(span.end, b, places=3)
        self.assertEqual(detector.asked, [(-35.0, 0.18)])

    def test_a_voice_with_too_few_pauses_is_an_error_naming_the_voice_file(self):
        """VK-24: the script has four sentences but the voice shows one pause: the error names the voice file and says what to change."""
        detector = FakePauseDetector([(0.0, 0.2), (2.0, 2.4), (5.0, 6.0)], 6.0)
        with self.assertRaises(AudioError) as cm:
            timeline(detector).spans(SCENES, Path("voice.mp3"))
        self.assertIn("voice.mp3", str(cm.exception))
        self.assertIn("fix:", str(cm.exception))

    def test_subtitles_hold_the_words_of_the_script_with_times_from_the_voice(self):
        """VK-24: the cues of the synthetic voice hold every word of the script once, run from the first tone to the last, and a clean voice gives no notes."""
        with tempfile.TemporaryDirectory() as tmp:
            path, detector, spans = voice_and_detector(Path(tmp))
            draft = VoiceSubtitleMaker(timeline(detector), CharShareCaptionSplitter()).make(SCENES, path)
        self.assertEqual(" ".join(c.text for c in draft.cues).split(), " ".join(t for _, t in SCENES).split())
        self.assertAlmostEqual(draft.cues[0].start, spans[0][0], places=3)
        self.assertAlmostEqual(draft.cues[-1].end, spans[-1][1], places=3)

    def test_a_sentence_much_longer_than_its_words_and_a_fast_caption_are_noted_for_a_listen(self):
        """VK-24 (TX-1): a one-word sentence given 4 s next to long ones, and a long caption squeezed into 0.5 s, each add a note naming the second."""
        long_text = "A rather long sentence here that has many words in it."
        scenes = [("SC-1", long_text + " Hi. " + long_text)]
        detector = FakePauseDetector([(0.0, 0.2), (5.2, 5.4), (9.4, 9.8)], 14.0)
        draft = VoiceSubtitleMaker(timeline(detector), CharShareCaptionSplitter()).make(scenes, Path("v.wav"))
        self.assertTrue(any("listen" in n for n in draft.notes), draft.notes)
        fast = VoiceSubtitleMaker(timeline(FakePauseDetector([(0.0, 0.1), (0.6, 5.0)], 5.5)), CharShareCaptionSplitter(), tolerance=100.0)
        self.assertTrue(any("characters per second" in n for n in fast.make([("SC-1", "A caption of about forty characters long. Ok.")], Path("v.wav")).notes))


class TestRetimer(unittest.TestCase):
    def retime(self, tmp: Path, plan: PausePlan, scenes=SCENES):
        path, detector, spans = voice_and_detector(tmp)
        out = WavVoiceRetimer(timeline(detector), CopyDecoder()).retime(scenes, path, plan, tmp / "out.wav")
        return path, out, spans

    def test_the_new_length_is_the_pieces_plus_the_pauses_of_the_plan(self):
        """VK-21: four sentences of 1.0, 1.0, 1.0 and 0.8 s with a lead of 0.15, 0.45 s inside a scene, 0.85 between scenes and 1.1 before the last scene and 0.4 at
        the end make 0.15 + 3.8 s of tones (plus the 0.09 s of padding of each piece) + 0.45 + 0.85 + 1.1 + 0.4 seconds; the input file is unchanged."""
        with tempfile.TemporaryDirectory() as tmp:
            import hashlib
            before = hashlib.sha256((write_voice(Path(tmp) / "v.wav", LENGTHS) and Path(tmp) / "v.wav").read_bytes()).hexdigest()
            path, out, _ = self.retime(Path(tmp), PausePlan())
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), before)
            # each piece is its sentence plus 0.04 s before and 0.05 s after (the pause is 0.4 s, the middle is further away)
            expected = 0.15 + (3.8 + 4 * 0.09) + 0.45 + 0.85 + 1.1 + 0.4
            self.assertAlmostEqual(seconds_of(out), expected, delta=0.01)

    def test_no_piece_is_silent_after_cutting_and_each_keeps_its_own_level(self):
        """VK-22: the root-mean-square level of every sentence in the new file, found at the place the plan puts it, is that of the tone it came from (nine, twelve,
        fifteen and twenty thousand over the square root of two) within 3 percent: no later piece is mute."""
        with tempfile.TemporaryDirectory() as tmp:
            _, out, _ = self.retime(Path(tmp), PausePlan(sentence_gap=0.45, scene_gap=0.85, before_last=1.1, lead=0.15))
            starts, t = [], 0.15
            for k, (seconds, _) in enumerate(LENGTHS):
                starts.append(t + 0.04)
                gap = [0.45, 0.85, 1.1, 0][k]
                t += seconds + 0.09 + gap
            for (seconds, amp), start in zip(LENGTHS, starts):
                level = rms(out, start + 0.1, start + seconds - 0.1)
                self.assertAlmostEqual(level / (amp / 2 ** 0.5), 1.0, delta=0.03, msg=f"{amp}")

    def test_dropped_sentences_leave_the_file_and_the_pause_before_the_last_scene_follows_the_rule(self):
        """VK-21: dropping sentence 2 removes 1.09 s of tone and its pause; the pause before the last scene is `before_last` and not `scene_gap`."""
        with tempfile.TemporaryDirectory() as tmp:
            _, whole, _ = self.retime(Path(tmp), PausePlan())
            full = seconds_of(whole)
            _, dropped, _ = self.retime(Path(tmp), PausePlan(drop=frozenset({2})))
            self.assertAlmostEqual(full - seconds_of(dropped), 1.09 + 0.45, delta=0.02)
            _, same, _ = self.retime(Path(tmp), PausePlan(before_last=3.1))
            self.assertAlmostEqual(seconds_of(same) - full, 2.0, delta=0.02)

    def test_dropping_every_sentence_is_an_error(self):
        """VK-21: nothing left to join is an AudioError that names the voice file."""
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(AudioError):
                self.retime(Path(tmp), PausePlan(drop=frozenset({1, 2, 3, 4})))

    def test_the_decoded_voice_must_be_mono_16_bit(self):
        """VK-21: a stereo file from a decoder that did not do its job is refused with an AudioError, not cut wrongly."""
        import wave
        with tempfile.TemporaryDirectory() as tmp:
            path, detector, _ = voice_and_detector(Path(tmp))
            stereo = Path(tmp) / "st.wav"
            with wave.open(str(stereo), "wb") as w:
                w.setnchannels(2), w.setsampwidth(2), w.setframerate(RATE)
                w.writeframes(bytes(4 * RATE))

            class Stereo(CopyDecoder):
                def decode(self, source, out):
                    Path(out).write_bytes(stereo.read_bytes())
                    return Path(out)
            with self.assertRaises(AudioError):
                WavVoiceRetimer(timeline(detector), Stereo()).retime(SCENES, path, PausePlan(), Path(tmp) / "o.wav")


class TestReviewFindings(unittest.TestCase):
    """Gaps found by the independent review of tasks S and T (D-070, 2026-11-12)."""

    def test_pieces_never_overlap_when_the_pauses_are_shorter_than_the_pads(self):
        """VK-22: with 0.05 s pauses (less than the 0.04 + 0.05 s of padding) the cuts fall in the middle of each pause: no sample is in two pieces, so the new file is
        exactly the pieces, the gaps and the lead and end."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            spans = write_voice(tmp / "v.wav", [(1.0, 9000), (1.0, 12000), (1.0, 15000), (1.0, 20000)], gap=0.05, lead=0.2, tail=0.3)
            gaps = [(0.0, spans[0][0])] + [(spans[i][1], spans[i + 1][0]) for i in range(3)] + [(spans[3][1], seconds_of(tmp / "v.wav"))]
            plan = PausePlan(sentence_gap=0.0, scene_gap=0.0, before_last=0.0, lead=0.0, end=0.0)
            out = WavVoiceRetimer(timeline(FakePauseDetector(gaps, seconds_of(tmp / "v.wav"))), CopyDecoder()).retime(SCENES, tmp / "v.wav", plan, tmp / "o.wav")
            # the first piece starts 0.04 s before its sentence, the last ends 0.05 s after: all in between is shared once
            expected = (spans[3][1] + 0.05) - (spans[0][0] - 0.04)
            self.assertAlmostEqual(seconds_of(out), expected, delta=0.001)

    def test_each_piece_fades_in_and_out_so_a_join_does_not_click(self):
        """VK-22: a voice of constant level (a hard cut of it would start and end at full level) cut with no padding starts its first piece near zero, is at full level after
        the 12 ms fade-in, and ends near zero."""
        import struct
        import wave
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            frames, t, gaps = [bytes(2 * round(0.2 * RATE))], 0.2, [(0.0, 0.2)]
            for k in range(2):
                frames.append(struct.pack("<h", 10000) * RATE)
                t += 1.0
                gaps.append((t, t + 0.4))
                frames.append(bytes(2 * round(0.4 * RATE)))
                t += 0.4
            with wave.open(str(tmp / "c.wav"), "wb") as w:
                w.setnchannels(1), w.setsampwidth(2), w.setframerate(RATE)
                w.writeframes(b"".join(frames))
            gaps[-1] = (gaps[-1][0], t)
            detector = FakePauseDetector(gaps, t)
            retimer = WavVoiceRetimer(timeline(detector), CopyDecoder(), pad_before=0.0, pad_after=0.0)
            out = retimer.retime([("SC-1", "One here. Two here.")], tmp / "c.wav", PausePlan(lead=0.0, end=0.0), tmp / "o.wav")
            with wave.open(str(out), "rb") as w:
                data = w.readframes(w.getnframes())
        samples = struct.unpack("<%dh" % (len(data) // 2), data)
        self.assertLess(abs(samples[0]), 100)
        self.assertGreater(samples[round(0.02 * RATE)], 9900)
        self.assertLess(abs(samples[round(1.0 * RATE) - 1]), 600)

    def test_the_new_voice_cannot_overwrite_the_old_one(self):
        """VK-21: asking for the same path as the input is an AudioError (the input is never touched)."""
        with tempfile.TemporaryDirectory() as tmp:
            path, detector, _ = voice_and_detector(Path(tmp))
            with self.assertRaises(AudioError):
                WavVoiceRetimer(timeline(detector), CopyDecoder()).retime(SCENES, path, PausePlan(), path)

    def test_the_default_tolerance_of_the_subtitle_maker_is_forty_percent(self):
        """VK-24: a sentence 30 percent off the length its words predict is not noted and one 50 percent off is, with the default tolerance."""
        def notes(first):
            # two sentences of equal length of text; the first gets `first` seconds of 10 s of speech
            detector = FakePauseDetector([(0.0, 0.0), (first, first + 0.2), (10.2, 11.0)], 11.0)
            maker = VoiceSubtitleMaker(timeline(detector), CharShareCaptionSplitter())
            return [n for n in maker.make([("SC-1", "Aaaa bbbb cccc dddd. Eeee ffff gggg hhhh.")], Path("v.wav")).notes if "listen" in n]
        self.assertEqual(notes(6.5), [])                 # 6.5 s of about 10.2 s: 30 percent over its share of 5.1
        self.assertTrue(notes(7.7))                      # 7.7 s: 50 percent over


class TestClipVoiceTimeline(unittest.TestCase):
    """VK-24, VK-54: a voice joined from one clip for each scene is timed scene by scene, so a pause inside a sentence cannot shift the sentences of the next scenes."""
    SCENES = [("SC-1", "First one here. Second one here, again."), ("SC-2", "Alone."), ("SC-3", "Closing line. Last words.")]
    WINDOWS = [(0.15, 6.15), (7.0, 8.0), (9.1, 11.1)]
    # SC-1: first sentence 0.2-2.0, second 2.8-6.0 with a comma pause 4.0-4.6; SC-2 speech 7.2-7.9; SC-3 speech 9.3-10.0 and 10.4-11.0 (a pause of 0.4 between sentences)
    GAPS = [(0.0, 0.2), (2.0, 2.8), (4.0, 4.6), (6.0, 7.2), (7.9, 9.3), (10.0, 10.4), (11.0, 11.4)]

    def spans(self, windows=None, gaps=None):
        from vidkit.audio import ClipVoiceTimeline
        detector = FakePauseDetector(self.GAPS if gaps is None else gaps, 11.4)
        return ClipVoiceTimeline(AbbreviationSentenceSplitter(), PauseSentenceTimer(), detector, self.WINDOWS if windows is None else windows, min_seconds=0.3).spans(self.SCENES, Path("v.wav"))

    def test_each_scene_is_timed_inside_its_own_window_and_a_comma_pause_stays_in_its_sentence(self):
        """The comma pause of SC-1 is not taken for the end of a sentence; the one-sentence scene runs from the first to the last sound; the scene after it is not shifted."""
        got = self.spans()
        self.assertEqual([(s.scene, s.text) for s in got], [("SC-1", "First one here."), ("SC-1", "Second one here, again."), ("SC-2", "Alone."), ("SC-3", "Closing line."), ("SC-3", "Last words.")])
        for span, (a, b) in zip(got, [(0.2, 2.0), (2.8, 6.0), (7.2, 7.9), (9.3, 10.0), (10.4, 11.0)]):
            self.assertAlmostEqual(span.start, a, places=2)
            self.assertAlmostEqual(span.end, b, places=2)
        self.assertEqual([(g.start, g.end) for g in got[1].pauses], [(4.0, 4.6)])

    def test_the_windows_must_be_one_for_each_scene_and_a_scene_with_too_few_pauses_is_named(self):
        """Two windows for three scenes, and a scene that shows no pause between its two sentences, are AudioErrors that name the voice (and the scene) and say what to change."""
        with self.assertRaises(AudioError) as cm:
            self.spans(windows=self.WINDOWS[:2])
        self.assertIn("fix:", str(cm.exception))
        with self.assertRaises(AudioError) as cm:
            self.spans(gaps=[g for g in self.GAPS if g != (10.0, 10.4)])
        self.assertIn("SC-3", str(cm.exception))
        self.assertIn("v.wav", str(cm.exception))


class TestLongestPauseTimer(unittest.TestCase):
    def test_the_longest_pauses_are_the_sentence_ends_even_when_a_comma_is_nearer_where_the_words_suggest(self):
        """VK-24: three sentences of 16, 32 and 72 characters in 9.5 s with pauses of 0.98, 0.5 (a comma inside the second) and 0.86 seconds: the two longest are the ends, the
        usual timer takes the comma because the words of the second sentence are few; too few pauses and one sentence are errors."""
        from vidkit.audio import LongestPauseSentenceTimer, Pause, Pauses
        pauses = Pauses((Pause(0.0, 0.2), Pause(1.36, 2.34), Pause(2.94, 3.44), Pause(4.93, 5.79), Pause(9.53, 9.87)), 9.87)
        sentences = ["a" * 16, "b" * 32, "c" * 72]
        got = LongestPauseSentenceTimer().time(sentences, pauses)
        self.assertEqual(got, [(0.2, 1.36), (2.34, 4.93), (5.79, 9.53)])
        self.assertNotEqual(PauseSentenceTimer().time(sentences, pauses), got)
        with self.assertRaises(AudioError):
            LongestPauseSentenceTimer().time(sentences, Pauses((Pause(0.0, 0.2), Pause(1.36, 2.34)), 5.0))
        with self.assertRaises(AudioError):
            LongestPauseSentenceTimer().time(["only one"], pauses)

    def test_a_clip_timeline_uses_the_timer_given_for_a_scene_and_the_default_for_the_others(self):
        """VK-24: with the longest-pause timer for SC-1 only, SC-1 ends its first sentence at the longer pause (2.0-2.8) and the other scene is timed as before."""
        from vidkit.audio import ClipVoiceTimeline, LongestPauseSentenceTimer
        scenes = [("SC-1", "First one. Second one is here, again, and here.")]
        detector = FakePauseDetector([(0.0, 0.2), (2.0, 2.3), (3.0, 4.0), (6.0, 6.4)], 6.4)
        plain = ClipVoiceTimeline(AbbreviationSentenceSplitter(), PauseSentenceTimer(), detector, [(0.0, 6.4)]).spans(scenes, Path("v.wav"))
        longest = ClipVoiceTimeline(AbbreviationSentenceSplitter(), PauseSentenceTimer(), detector, [(0.0, 6.4)], scene_timers={"SC-1": LongestPauseSentenceTimer()}).spans(scenes, Path("v.wav"))
        self.assertEqual((plain[0].end, longest[0].end), (2.0, 3.0))


class TestSceneVoiceJoiner(unittest.TestCase):
    def test_windows_are_where_each_clip_is_in_the_joined_voice(self):
        """VK-54: the same three clips as `join` makes (1.0, 0.5 and 2.0 s) are at 0.15-1.15, 2.0-2.5 and 3.6-5.6 s of the joined voice with the default plan."""
        from vidkit.audio import WavSceneVoiceJoiner
        with tempfile.TemporaryDirectory() as tmp:
            windows = WavSceneVoiceJoiner(CopyDecoder()).windows(self.clips(Path(tmp)), PausePlan())
        for got, want in zip(windows, [(0.15, 1.15), (2.0, 2.5), (3.6, 5.6)]):
            self.assertAlmostEqual(got[0], want[0], places=3)
            self.assertAlmostEqual(got[1], want[1], places=3)


    def clips(self, tmp: Path, lengths=(1.0, 0.5, 2.0), amps=(9000, 12000, 15000)):
        paths = []
        for k, (seconds, amp) in enumerate(zip(lengths, amps)):
            write_voice(tmp / f"SC-{k + 1}.wav", [(seconds, amp)], gap=0.0, lead=0.0, tail=0.0)
            paths.append(tmp / f"SC-{k + 1}.wav")
        return paths

    def test_the_length_is_the_clips_plus_the_pauses_of_the_plan_and_every_clip_keeps_its_level(self):
        """VK-54: three clips of 1.0, 0.5 and 2.0 s with a lead of 0.15, 0.85 between scenes, 1.1 before the last clip and 0.4 at the end make 0.15 + 3.5 + 0.85 + 1.1 + 0.4
        seconds; each clip is found at its place with the level it had (nine, twelve and fifteen thousand over the square root of two) and the pauses are silent."""
        from vidkit.audio import WavSceneVoiceJoiner
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            out = WavSceneVoiceJoiner(CopyDecoder()).join(self.clips(tmp), PausePlan(), tmp / "o.wav")
            self.assertAlmostEqual(seconds_of(out), 0.15 + 3.5 + 0.85 + 1.1 + 0.4, delta=0.01)
            starts = [0.15, 0.15 + 1.0 + 0.85, 0.15 + 1.0 + 0.85 + 0.5 + 1.1]
            for (seconds, amp), start in zip(((1.0, 9000), (0.5, 12000), (2.0, 15000)), starts):
                self.assertAlmostEqual(rms(out, start + 0.05, start + seconds - 0.05) / (amp / 2 ** 0.5), 1.0, delta=0.03)
            self.assertLess(rms(out, 1.2, 1.9), 5)
            self.assertLess(rms(out, 2.55, 3.55), 5)

    def test_no_clips_a_clip_of_another_rate_and_a_stereo_clip_are_errors_naming_the_file(self):
        """VK-54: an empty list, a clip with another sample rate than the first and a decoded clip that is not mono are AudioErrors that name the file."""
        import wave
        from vidkit.audio import WavSceneVoiceJoiner
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            joiner = WavSceneVoiceJoiner(CopyDecoder())
            with self.assertRaises(AudioError):
                joiner.join([], PausePlan(), tmp / "o.wav")
            paths = self.clips(tmp, (1.0, 1.0), (9000, 9000))
            with wave.open(str(paths[1]), "wb") as w:
                w.setnchannels(1), w.setsampwidth(2), w.setframerate(22050)
                w.writeframes(bytes(2 * 22050))
            with self.assertRaises(AudioError) as cm:
                joiner.join(paths, PausePlan(), tmp / "o.wav")
            self.assertIn("SC-2.wav", str(cm.exception))
            with wave.open(str(paths[1]), "wb") as w:
                w.setnchannels(2), w.setsampwidth(2), w.setframerate(RATE)
                w.writeframes(bytes(4 * RATE))
            with self.assertRaises(AudioError) as cm:
                joiner.join(paths, PausePlan(), tmp / "o.wav")
            self.assertIn("SC-2", str(cm.exception))
