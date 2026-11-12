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
            before = (Path(tmp) / "v.wav")
            path, out, _ = self.retime(Path(tmp), PausePlan())
            data = path.read_bytes()
            self.assertEqual(data, before.read_bytes())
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
