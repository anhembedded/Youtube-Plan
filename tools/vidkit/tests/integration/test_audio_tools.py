import os
import subprocess
import tempfile
import unittest
import wave
from pathlib import Path

from tests.fakes.voices import rms, seconds_of, write_voice
from vidkit.audio import (AbbreviationSentenceSplitter, CharShareCaptionSplitter, MtimeFreshness, PausePlan, PauseSentenceTimer, PauseVoiceTimeline, SrtReader, SrtWriter,
                          VoiceSubtitleMaker, WavVoiceRetimer)
from vidkit.media import FfmpegAudioDecoder, FfmpegLevelMeter, FfmpegPauseDetector, MediaError

SENTENCES = [(1.0, 9000), (1.2, 12000), (0.9, 15000), (1.1, 20000)]
SCENES = [("SC-1", "First line is here. Second line is here."), ("SC-2", "Third line is here. Last line is here.")]


def to_mp3(wav: Path, mp3: Path) -> None:
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav.as_posix(), "-ac", "1", "-ar", "44100", mp3.as_posix()], check=True)


def timeline() -> PauseVoiceTimeline:
    return PauseVoiceTimeline(AbbreviationSentenceSplitter(), PauseSentenceTimer(), FfmpegPauseDetector())


class TestFfmpegAudio(unittest.TestCase):
    def test_pauses_and_length_are_read_back_from_a_voice_with_known_silences(self):
        """VK-24: a synthetic voice with 0.2 s of lead, four tones, 0.4 s between them and 0.3 s of tail gives five pauses at the seconds they were made (within
        50 ms) and the length of the file; a missing file is a MediaError naming it."""
        with tempfile.TemporaryDirectory() as tmp:
            wav = Path(tmp) / "v.wav"
            spans = write_voice(wav, SENTENCES)
            found = FfmpegPauseDetector().pauses(wav, -35.0, 0.18)
            self.assertAlmostEqual(found.total, seconds_of(wav), delta=0.05)
            self.assertEqual(len(found.gaps), 5)
            for gap, expected in zip(found.gaps[1:4], [(spans[i][1], spans[i + 1][0]) for i in range(3)]):
                self.assertAlmostEqual(gap.start, expected[0], delta=0.05)
                self.assertAlmostEqual(gap.end, expected[1], delta=0.05)
            with self.assertRaises(MediaError) as cm:
                FfmpegPauseDetector().pauses(Path(tmp) / "none.wav", -35.0, 0.18)
            self.assertIn("none.wav", str(cm.exception))

    def test_decoding_gives_mono_16_bit_and_the_mean_level_follows_the_gain(self):
        """VK-21, VK-23: an mp3 decodes to a mono 16-bit WAV of the same length; the mean volume of a tone 6 dB quieter reads 6 dB lower (within 0.3)."""
        import wave
        with tempfile.TemporaryDirectory() as tmp:
            wav, mp3 = Path(tmp) / "v.wav", Path(tmp) / "v.mp3"
            write_voice(wav, [(2.0, 16000)], gap=0.0, lead=0.0, tail=0.0)
            to_mp3(wav, mp3)
            out = FfmpegAudioDecoder().decode(mp3, Path(tmp) / "d.wav")
            with wave.open(str(out), "rb") as w:
                self.assertEqual((w.getnchannels(), w.getsampwidth(), w.getframerate()), (1, 2, 44100))
            self.assertAlmostEqual(seconds_of(out), 2.0, delta=0.1)
            self.assertGreaterEqual(FfmpegPauseDetector().pauses(mp3, -35.0, 0.18).total, 2.0)    # the length of the header (at least 2.0 s)
            quiet = Path(tmp) / "q.wav"
            write_voice(quiet, [(2.0, 8000)], gap=0.0, lead=0.0, tail=0.0)
            self.assertAlmostEqual(FfmpegLevelMeter().mean_db(wav) - FfmpegLevelMeter().mean_db(quiet), 6.0, delta=0.3)


class TestRetimeAndSubtitles(unittest.TestCase):
    def test_a_voice_is_retimed_through_real_ffmpeg_and_the_subtitles_are_made_again_for_it(self):
        """VK-21, VK-22, VK-24: an mp3 voice of four sentences is retimed with the second sentence dropped; every kept sentence is loud in the new file; the
        subtitles made for the new voice and the shortened script hold the three sentences at the new seconds; the old subtitles are stale once the new voice is
        newer, and a made file is fresh."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            wav, mp3, new, srt = tmp / "v.wav", tmp / "v.mp3", tmp / "new.wav", tmp / "v.srt"
            write_voice(wav, SENTENCES)
            to_mp3(wav, mp3)
            maker = VoiceSubtitleMaker(timeline(), CharShareCaptionSplitter())
            SrtWriter().write(maker.make(SCENES, mp3).cues, srt)
            self.assertFalse(MtimeFreshness().is_stale(srt, [mp3]))
            retimer = WavVoiceRetimer(timeline(), FfmpegAudioDecoder())
            retimer.retime(SCENES, mp3, PausePlan(drop=frozenset({2})), new)
            os.utime(new, (srt.stat().st_atime + 5, srt.stat().st_mtime + 5))
            self.assertTrue(MtimeFreshness().is_stale(srt, [new]))
            shorter = [("SC-1", "First line is here."), ("SC-2", "Third line is here. Last line is here.")]
            cues = maker.make(shorter, new).cues
            starts, t = [], 0.15
            for k, (seconds, _) in enumerate(SENTENCES):
                if k != 1:
                    starts.append(t + 0.04)
                    t += seconds + 0.09 + {0: 1.1, 2: 0.45}.get(k, 0)
            self.assertEqual(len(cues), 3)
            for cue, expected in zip(cues, starts):
                self.assertAlmostEqual(cue.start, expected, delta=0.1)
            for (seconds, amp), start in zip([SENTENCES[0], SENTENCES[2], SENTENCES[3]], starts):
                self.assertGreater(rms(new, start + 0.1, start + seconds - 0.1), amp / 2 ** 0.5 * 0.9)
            back = SrtReader().read(SrtWriter().write(cues, tmp / "n.srt"))
            self.assertEqual([c.text for c in back], [c.text for c in cues])


class TestMusicBedMix(unittest.TestCase):
    def test_ducked_stem_follows_two_voice_cues_and_recovers_at_end(self):
        """Measure the post-duck background at both cues and after release."""
        from vidkit.core import SoundCue
        from vidkit.media import FfmpegSoundMixer
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            voice, bed = root / "voice.wav", root / "bed.wav"
            write_voice(voice, [(1.0, 12000)], gap=0.0, lead=0.0, tail=0.0)
            write_voice(bed, [(6.0, 4000)], gap=0.0, lead=0.0, tail=0.0)
            cues = [SoundCue(voice, 0.5, kind="voice"),
                    SoundCue(voice, 2.5, kind="voice"),
                    SoundCue(bed, 0.0, kind="bgm")]
            mixer = FfmpegSoundMixer()
            ducked = mixer.mix_ducked_background(cues, 6.0, root / "ducked.wav")
            plain = mixer.mix(cues[-1:], 6.0, root / "plain.wav")
            for start, end in ((0.75, 1.3), (2.75, 3.3)):
                self.assertLess(rms(ducked, start, end), 0.7 * rms(plain, start, end))
            self.assertAlmostEqual(rms(ducked, 5.0, 5.8) / rms(plain, 5.0, 5.8), 1.0, delta=0.01)
            with wave.open(str(ducked)) as track:
                self.assertEqual(track.getnframes(), 6 * track.getframerate())

    def test_a_looped_bed_ends_up_about_28_db_under_the_voice_in_the_mixed_track(self):
        """VK-23 (CH-11): a 1 s bed looped under a 2 s voice tone over 6 s, planned 28 dB below the voice from measured mean levels, is 28 dB under the voice in the mix
        (the level of the part with only the bed against the part with the voice, within 1.5 dB) and keeps playing after the voice ends (it is looped)."""
        from vidkit.audio import BelowVoiceBedPlanner
        from vidkit.core import SoundCue
        from vidkit.media import FfmpegSoundMixer
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            voice, bed, out = tmp / "voice.wav", tmp / "bed.wav", tmp / "mix.wav"
            write_voice(voice, [(2.0, 16000)], gap=0.0, lead=0.0, tail=0.0)
            write_voice(bed, [(1.0, 6000)], gap=0.0, lead=0.0, tail=0.0)
            meter = FfmpegLevelMeter()
            cue = BelowVoiceBedPlanner().cue(bed, meter.mean_db(voice), meter.mean_db(bed), 28.0)
            FfmpegSoundMixer().mix([SoundCue(voice, 0.0, 0.0), cue], 6.0, out)
            voice_part, bed_part = rms(out, 0.2, 1.8), rms(out, 3.0, 5.0)
            self.assertGreater(bed_part, 1.0)                                # the bed is still playing at 5 s: it looped
            import math
            self.assertAlmostEqual(20 * math.log10(voice_part / bed_part), 28.0, delta=1.5)


class TestSilentFile(unittest.TestCase):
    def test_a_silent_file_is_named_silent_not_blamed_on_a_missing_stream(self):
        """VK-23: the mean level of a file of zeros is minus infinity; the error says the file is silent and names it (it said to check for an audio stream)."""
        with tempfile.TemporaryDirectory() as tmp:
            quiet = Path(tmp) / "zero.wav"
            write_voice(quiet, [(1.0, 0)], gap=0.0, lead=0.0, tail=0.0)
            with self.assertRaises(MediaError) as cm:
                FfmpegLevelMeter().mean_db(quiet)
        self.assertIn("silent", str(cm.exception))
        self.assertIn("zero.wav", str(cm.exception))


class TestClipAndSpeedMix(unittest.TestCase):
    def test_a_clip_plays_only_its_part_and_a_speed_changes_its_length_and_a_gain_its_level(self):
        """VK-25: from a 4 s tone, the clip 1 to 3 s plays 2 s; at speed 2.0 it plays 1 s; a cue 6 dB quieter has half the level of the same cue at 0 dB (within 0.02); the mixed track is
        silent after the clip ends."""
        from vidkit.core import SoundCue
        from vidkit.media import FfmpegSoundMixer
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            tone = tmp / "tone.wav"
            write_voice(tone, [(4.0, 16000)], gap=0.0, lead=0.0, tail=0.0)
            mixer = FfmpegSoundMixer()
            mixer.mix([SoundCue(tone, 0.0, 0.0, clip=(1.0, 3.0))], 5.0, tmp / "clip.wav")
            self.assertGreater(rms(tmp / "clip.wav", 0.2, 1.8), 5000)
            self.assertLess(rms(tmp / "clip.wav", 2.3, 4.0), 50)
            mixer.mix([SoundCue(tone, 0.0, 0.0, clip=(1.0, 3.0), speed=2.0)], 5.0, tmp / "fast.wav")
            self.assertGreater(rms(tmp / "fast.wav", 0.1, 0.9), 5000)
            self.assertLess(rms(tmp / "fast.wav", 1.3, 4.0), 50)
            mixer.mix([SoundCue(tone, 0.0, 0.0)], 5.0, tmp / "plain.wav")
            mixer.mix([SoundCue(tone, 0.0, -6.0)], 5.0, tmp / "quiet.wav")
            self.assertAlmostEqual(rms(tmp / "quiet.wav", 0.5, 3.5) / rms(tmp / "plain.wav", 0.5, 3.5), 0.5, delta=0.02)
