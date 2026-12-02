from PIL import Image
import tempfile
import unittest
from pathlib import Path

from tests.fakes.doubles import FakeStopwatch, make_ctx, make_picture
from vidkit.core import Composition
from vidkit.media import FallbackProbe, FfmpegEncoder, FfmpegInfoProbe, FfprobeProbe
from vidkit.niche import SingleObjectRequest, SingleObjectUseCase
from vidkit.render import FrameSceneRenderer, ParallelSceneRenderer


class TestParallelThroughFfmpeg(unittest.TestCase):
    def test_parallel_and_sequential_renders_give_clips_of_the_same_size_and_length(self):
        """VK-32, VK-03: a 1 s clip rendered on two worker processes through the real encoder has the composition's size, fps and length, and the
        same decoded content as the sequential render (same bytes in, same file out)."""
        comp = Composition(270, 480, 30, 1.0)
        scene = SingleObjectUseCase().build(SingleObjectRequest(make_picture(), "Short sword", "The Met", comp))
        probe = FallbackProbe(FfprobeProbe(), FfmpegInfoProbe())
        with tempfile.TemporaryDirectory() as tmp:
            outs = {}
            for name, renderer in (("seq", FrameSceneRenderer(FakeStopwatch())), ("par", ParallelSceneRenderer(FakeStopwatch(), workers=2, chunk=5))):
                outs[name] = Path(tmp) / f"{name}.mp4"
                renderer.render(scene, make_ctx(), FfmpegEncoder(), None, outs[name])
                facts = probe.facts(outs[name])
                self.assertEqual((facts.width, facts.height, facts.video_streams), (270, 480, 1), name)
                self.assertAlmostEqual(facts.duration, 1.0, delta=1 / 30)
            self.assertEqual(outs["seq"].read_bytes(), outs["par"].read_bytes())


class TestSequenceThroughFfmpeg(unittest.TestCase):
    def test_two_scene_clip_with_a_crossfade_join_has_the_expected_duration(self):
        """VK-10, VK-11, VK-03: two 1 s scenes joined by a 6-frame crossfade give one 2 s clip (the join overlaps frames, it does not add time)."""
        from vidkit.core import PillowFrameBlender, SmoothStep
        from vidkit.scene import Crossfade, Join, SequentialScene, Slot
        comp = Composition(54, 96, 30, 1.0)
        a = SingleObjectUseCase().build(SingleObjectRequest(make_picture(), "One", "The Met", comp))
        b = SingleObjectUseCase().build(SingleObjectRequest(make_picture(rect=(150, 100, 250, 220)), "Two", "The Met", comp))
        seq = SequentialScene("Q", Composition(54, 96, 30, 2.0), [a, b], [Slot(0, 30), Slot(30, 30)], [Join(6, Crossfade(PillowFrameBlender()))], SmoothStep())
        probe = FallbackProbe(FfprobeProbe(), FfmpegInfoProbe())
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "q.mp4"
            FrameSceneRenderer(FakeStopwatch()).render(seq, make_ctx(), FfmpegEncoder(), None, out)
            facts = probe.facts(out)
        self.assertEqual((facts.width, facts.height, facts.video_streams), (54, 96, 1))
        self.assertAlmostEqual(facts.duration, 2.0, delta=1 / 30)


class TestEveryEncoder(unittest.TestCase):
    def test_every_encoder_writes_the_file_and_leaves_none_on_failure(self):
        """VK-47, VK-42: each real encoder writes `out` from the frames it is given, and when the frame source fails the caller sees that error
        and no partial file remains (the shared contract for implementations of `Encoder`)."""
        from tests.contracts import check_samples
        from vidkit.render import Encoder
        comp = Composition(16, 16, 30, 0.5)
        from vidkit.media import PngSequenceEncoder, ProResAlphaEncoder
        samples = {FfmpegEncoder: FfmpegEncoder, PngSequenceEncoder: PngSequenceEncoder, ProResAlphaEncoder: ProResAlphaEncoder}
        for cls, enc in check_samples(self, Encoder, samples):
            depth, name = (4, "o.mov") if cls is ProResAlphaEncoder else (4, "o_png") if cls is PngSequenceEncoder else (3, "o.mp4")    # the alpha encoders take RGBA frames (VK-140)
            with self.subTest(cls.__name__), tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp) / name
                enc.encode(iter([b"\x20" * (16 * 16 * depth)] * 15), comp, None, out)
                self.assertTrue(out.exists())

                def broken():
                    yield b"\x20" * (16 * 16 * depth)
                    raise RuntimeError("boom")
                bad = Path(tmp) / ("bad_" + name)
                with self.assertRaises(RuntimeError):
                    enc.encode(broken(), comp, None, bad)
                self.assertFalse(bad.exists())


class TestEncoderCutShort(unittest.TestCase):
    def test_regression_short_audio_does_not_silently_cut_the_video(self):
        """Found by the independent review of EPIC-009O (2026-11-12): a 3 s video with 1 s of audio ended with exit 0 and a 1 s file, 20 frames never
        read (`-shortest`). Now the video keeps its length (3 s, all frames read) and the audio simply ends early; a longer audio is cut at the video's end."""
        from vidkit.audio import WaveTrackWriter
        probe = FallbackProbe(FfprobeProbe(), FfmpegInfoProbe())
        frame = b"\x20" * (16 * 16 * 3)
        with tempfile.TemporaryDirectory() as tmp:
            short_audio, long_audio = WaveTrackWriter().silence(Path(tmp) / "s.wav", 1.0), WaveTrackWriter().silence(Path(tmp) / "l.wav", 4.0)
            for name, seconds, wav, frames in (("short", 3.0, short_audio, 90), ("long", 2.0, long_audio, 60)):
                out = Path(tmp) / f"{name}.mp4"
                FfmpegEncoder().encode(iter([frame] * frames), Composition(16, 16, 30, seconds), wav, out)
                facts = probe.facts(out)
                self.assertAlmostEqual(facts.duration, seconds, delta=1 / 30, msg=name)
                self.assertEqual(facts.audio_streams, 1, name)

    def test_regression_frame_source_error_after_ffmpeg_started_leaves_no_file(self):
        """VK-42, found by the review of 2026-11-12 (incident: untested cleanup path): ffmpeg has already created the output when the frame source fails on frame 11; the encoder kills it and removes the file."""
        def frames():
            for _ in range(10):
                yield b"\x20" * (16 * 16 * 3)
            raise RuntimeError("source failed on frame 11")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "o.mp4"
            with self.assertRaises(RuntimeError):
                FfmpegEncoder().encode(frames(), Composition(16, 16, 30, 1.0), None, out)
            self.assertFalse(out.exists())


class TestSoundMixer(unittest.TestCase):
    def test_mixed_track_has_the_length_asked_for_and_the_cue_sits_at_its_start(self):
        """Sound mixer (loudness and voice levels are not covered here): two 1 s tones mixed at 0.5 s and 2.0 s into a 3 s track give a 3 s file that is silent before the first cue and between them, loud
        where a cue plays; a cue running past the end is cut."""
        import math
        import struct
        import wave
        from vidkit.core import SoundCue
        from vidkit.media import FfmpegSoundMixer
        with tempfile.TemporaryDirectory() as tmp:
            tone = Path(tmp) / "tone.wav"
            with wave.open(str(tone), "wb") as w:
                w.setnchannels(1), w.setsampwidth(2), w.setframerate(48000)
                w.writeframes(b"".join(struct.pack("<h", int(12000 * math.sin(2 * math.pi * 440 * i / 48000))) for i in range(48000)))
            out = FfmpegSoundMixer().mix([SoundCue(tone, 0.5, 0.0), SoundCue(tone, 2.5, -6.0)], 3.0, Path(tmp) / "mix.wav")
            with wave.open(str(out), "rb") as w:
                rate, n, ch = w.getframerate(), w.getnframes(), w.getnchannels()
                data = w.readframes(n)
            self.assertEqual((rate, ch), (48000, 2))
            self.assertAlmostEqual(n / rate, 3.0, delta=0.02)

            def peak(a, b):
                seg = struct.unpack("<%dh" % ((int(b * rate) - int(a * rate)) * 2), data[int(a * rate) * 4:int(b * rate) * 4])
                return max(abs(v) for v in seg)
            self.assertLess(peak(0.0, 0.4), 50)                  # silent before the first cue
            self.assertGreater(peak(0.6, 1.4), 8000)             # first cue at full level
            self.assertLess(peak(1.7, 2.4), 50)                  # silent between cues
            self.assertTrue(4000 < peak(2.6, 2.9) < 8000)        # second cue 6 dB quieter, cut at 3.0 s


class TestSoundMixerLoudness(unittest.TestCase):
    def test_track_is_set_to_the_target_loudness_and_peak(self):
        """VK-23 (loudness): a quiet 10 s speech-like tone (about -35 LUFS) mixed with a `Loudness(-14, -1.5)` reads -14 LUFS (within 1.5) and no true peak above -1.5 dBTP,
        measured with ffmpeg `ebur128`; the same mix without it stays quiet (the target is what moved it)."""
        import math
        import re
        import struct
        import subprocess
        import wave
        from vidkit.core import Loudness, SoundCue
        from vidkit.media import FfmpegSoundMixer

        def measure(path):
            run = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
            summary = run.stderr[run.stderr.rindex("Summary:"):]
            return float(re.search(r"I:\s+(-?[\d.]+) LUFS", summary).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", summary).group(1))
        with tempfile.TemporaryDirectory() as tmp:
            tone = Path(tmp) / "tone.wav"
            with wave.open(str(tone), "wb") as w:
                w.setnchannels(1), w.setsampwidth(2), w.setframerate(48000)
                w.writeframes(b"".join(struct.pack("<h", int(300 * math.sin(2 * math.pi * 440 * i / 48000) * (1 + math.sin(i / 5000)))) for i in range(480000)))
            mixer = FfmpegSoundMixer()
            plain = measure(mixer.mix([SoundCue(tone, 0.0, 0.0)], 10.0, Path(tmp) / "plain.wav"))
            set_ = measure(mixer.mix([SoundCue(tone, 0.0, 0.0)], 10.0, Path(tmp) / "set.wav", Loudness(-14.0, -1.5)))
            self.assertLess(plain[0], -25)
            self.assertAlmostEqual(set_[0], -14.0, delta=1.5)
            self.assertLessEqual(set_[1], -1.5 + 0.3)


class TestRealAssetRegister(unittest.TestCase):
    def test_the_asset_register_of_video_07_has_no_problems(self):
        """VK-20: the register in section 7 of the real script of video 07 reads and every row is complete (files exist, IDs match, source and licence
        recorded); a real file is the point of this test, so it lives with the integration tests."""
        from vidkit.assets import MarkdownAssetRegister
        root = Path(__file__).resolve().parents[4] / "Docs" / "Niches" / "AMN-8_Museum-Object-Stories" / "Videos" / "dong-son-short-sword-2026"
        reg = MarkdownAssetRegister(dropped=("bỏ", "dropped"))
        records = reg.read(root / "S2_facts-and-script.md")
        self.assertGreaterEqual(len(records), 9)
        self.assertEqual(reg.check(records, root), [])


class TestRealVideoProjects(unittest.TestCase):
    ROOT = Path(__file__).resolve().parents[4]

    def test_the_vidkit_projects_of_video_07_are_complete(self):
        """VK-52: the English and Vietnamese projects of video 07 (found under its `produce` folder) load and check clean: every input exists and the asset
        register matches the files."""
        from vidkit.project import main
        video = self.ROOT / "Docs" / "Niches" / "AMN-8_Museum-Object-Stories" / "Videos" / "dong-son-short-sword-2026"
        self.assertEqual(main(["video-check", str(video), "--repo", str(self.ROOT)]), 0)

    def test_the_scenes_of_video_07_build_from_the_project_and_lint_clean(self):
        """VK-30 (D-081): the scene file, script, subtitles and voice of VP-001 build into a video (eight scenes timed by the voice) and the lint rules find
        no error; this is the fast check of the rebuild (the full render takes minutes and is run by hand)."""
        from vidkit.project import main
        video = self.ROOT / "Docs" / "Niches" / "AMN-8_Museum-Object-Stories" / "Videos" / "dong-son-short-sword-2026" / "produce" / "VP-001_en"
        self.assertEqual(main(["video-build", str(video), "--lint-only", "--repo", str(self.ROOT)]), 0)

    def test_the_vietnamese_project_builds_from_the_scene_file_of_the_english_one_and_lints_clean(self):
        """VK-38: VP-002 (Vietnamese) names the scene file of VP-001 (English) in its `inputs.scenes`; with its own voice, subtitles, `phrases` and `$lang` texts it builds
        the same eight scenes and the lint finds no error."""
        from vidkit.project import main
        video = self.ROOT / "Docs" / "Niches" / "AMN-8_Museum-Object-Stories" / "Videos" / "dong-son-short-sword-2026" / "produce" / "VP-002_vi"
        self.assertEqual(main(["video-build", str(video), "--lint-only", "--repo", str(self.ROOT)]), 0)
        from vidkit.project import JsonProjectLoader
        from vidkit.project.impl.video_build_cli import compose_video, load_pack
        project = JsonProjectLoader(self.ROOT).load(video)
        built, _, _ = compose_video(project, load_pack(project, self.ROOT))
        english = JsonProjectLoader(self.ROOT).load(video.parent / "VP-001_en")
        built_en, _, _ = compose_video(english, load_pack(english, self.ROOT))
        names = lambda b: [p.scene_name for p in b.scene.placed_layers() if p.scene_name][::1]
        self.assertEqual(sorted(set(names(built))), sorted(set(names(built_en))))
        self.assertEqual(sorted(set(names(built))), [f"SC-{k}" for k in range(1, 9)])
        self.assertNotEqual(built.seconds, built_en.seconds)       # each language has the length of its own voice

    def test_video_frame_writes_the_frame_asked_for_and_refuses_a_second_outside_the_video(self):
        """VK-02: `video-frame --at 5 5.004` of VP-001 writes two PNG files of the video's size (named to the millisecond, so they do not overwrite each other) and
        a second beyond the end or before the start is an error (exit 1) that writes nothing."""
        import tempfile
        from vidkit.project import main
        video = self.ROOT / "Docs" / "Niches" / "AMN-8_Museum-Object-Stories" / "Videos" / "dong-son-short-sword-2026" / "produce" / "VP-001_en"
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(main(["video-frame", str(video), "--at", "5", "5.004", "--out", tmp, "--repo", str(self.ROOT)]), 0)
            files = sorted(Path(tmp).glob("*.png"))
            self.assertEqual([f.name for f in files], ["t0005.000.png", "t0005.004.png"])
            self.assertEqual(Image.open(files[0]).size, (1080, 1920))
        with tempfile.TemporaryDirectory() as tmp:
            for bad in ("999", "-1"):
                self.assertEqual(main(["video-frame", str(video), "--at", bad, "--out", tmp, "--repo", str(self.ROOT)]), 1)
            self.assertEqual(list(Path(tmp).glob("*.png")), [])

    def test_project_ids_are_unique_in_the_whole_repo_start_their_folder_and_are_listed_in_the_niche_index(self):
        """D-080: every `produce/VP-*` folder of every niche has a distinct id that starts its name and appears in the `Videos/README.md` of its niche, so a
        project cannot be added without being numbered and indexed."""
        from vidkit.project import JsonProjectLoader
        loader, seen = JsonProjectLoader(self.ROOT), {}
        for video in sorted((self.ROOT / "Docs" / "Niches").glob("*/Videos/*")):
            for folder in loader.find(video):
                project = loader.load(folder)
                self.assertNotIn(project.id, seen, f"{project.id} is used by {seen.get(project.id)} and {folder}")
                seen[project.id] = folder
                index = (video.parent / "README.md").read_text(encoding="utf-8")
                self.assertIn(project.id, index, f"{project.id} is not listed in {video.parent / 'README.md'}")
        self.assertGreaterEqual(len(seen), 2)
