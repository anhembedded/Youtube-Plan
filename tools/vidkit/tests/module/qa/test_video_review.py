import tempfile
import unittest
from pathlib import Path

from PIL import Image

from tests.fakes.doubles import FakeGrabber, FakeMeter
from vidkit.qa import GridSheetMaker, Levels, MeterVideoChecks, ReviewProfile, SubtitleLine

PATH = Path("v.mp4")


def rows(meter, cues=None, seconds=10.0, fps=10.0, profile=None):
    return {r.id: r for r in MeterVideoChecks(meter, profile).rows(PATH, seconds, fps, cues)}


class TestVideoChecks(unittest.TestCase):
    def test_a_clean_video_passes_every_check_and_keeps_the_ids_of_the_rubric(self):
        """VK-26: loudness -14, peak -2, no silence, black, freeze, flash or still run gives PASS (or INFO) on AU-1 to AU-5, VI-1 to VI-3, MO-0, MO-8 to MO-10, and the
        rows come in the order of the rubric."""
        got = MeterVideoChecks(FakeMeter()).rows(PATH, 10.0, 10.0)
        self.assertEqual([r.id for r in got], ["AU-1", "AU-2", "AU-3", "AU-5", "AU-4", "VI-1", "VI-2", "VI-3", "MO-8", "MO-9", "MO-0", "MO-10"])
        self.assertEqual({r.verdict for r in got}, {"PASS", "INFO"})

    def test_loudness_is_checked_against_the_target_with_an_inclusive_tolerance(self):
        """VK-26 (AU-1, AU-2): -15.0 passes with a tolerance of 1.0 (the edge) and -15.1 is a FLAG; a peak above the limit is a FLAG; a meter that read nothing is a
        FLAG, never a pass."""
        self.assertEqual(rows(FakeMeter(Levels(-15.0, 5.0, -2.0)))["AU-1"].verdict, "PASS")
        self.assertEqual(rows(FakeMeter(Levels(-15.1, 5.0, -2.0)))["AU-1"].verdict, "FLAG")
        self.assertEqual(rows(FakeMeter(Levels(-14.0, 5.0, -0.9)))["AU-2"].verdict, "FLAG")
        self.assertEqual(rows(FakeMeter(Levels(-14.0, 5.0, -1.0)))["AU-2"].verdict, "PASS")
        blind = rows(FakeMeter(Levels(None, None, None)))
        self.assertEqual((blind["AU-1"].verdict, blind["AU-2"].verdict), ("FLAG", "FLAG"))
        self.assertEqual(rows(FakeMeter(Levels(-20.0, 5.0, -2.0)), profile=ReviewProfile(target_lufs=-20.0))["AU-1"].verdict, "PASS")

    def test_silence_inside_the_speech_is_reported_but_the_leading_and_closing_silence_are_not(self):
        """VK-26 (AU-4, AU-5): a silence from 3 to 4 s inside a 10 s video asks for a REVIEW; one that ends at 0.6 s is the start (AU-5 reports when the speech begins);
        one that runs to the end is the end card and is not inside the speech."""
        self.assertEqual(rows(FakeMeter(silence=[(3.0, 4.0)]))["AU-4"].verdict, "REVIEW")
        start = rows(FakeMeter(silence=[(0.0, 0.6)]))
        self.assertEqual((start["AU-4"].verdict, start["AU-5"].verdict, start["AU-5"].value), ("PASS", "REVIEW", "0.60 s"))
        self.assertEqual(rows(FakeMeter(silence=[(9.0, None)]))["AU-4"].verdict, "PASS")
        self.assertIn("3.0-4.0", rows(FakeMeter(silence=[(3.0, 4.0)]))["AU-4"].value)

    def test_black_and_frozen_pictures_are_reported_with_their_seconds(self):
        """VK-26 (VI-1, VI-2): a black stretch is a FLAG and a frozen one a REVIEW (the end card may freeze on purpose); both name the seconds."""
        got = rows(FakeMeter(black=[(2.0, 2.5)], freeze=[(5.0, 2.0)]))
        self.assertEqual((got["VI-1"].verdict, got["VI-1"].value), ("FLAG", "2.0-2.5"))
        self.assertEqual((got["VI-2"].verdict, got["VI-2"].value), ("REVIEW", "5.0+2.0"))

    def test_motion_rows_find_cuts_the_still_run_and_ask_for_one_pass_over_the_frames(self):
        """VK-26 (MO-8, MO-10): in 100 frames at 10 fps with one cut at frame 50 and a dead picture from 6 s to 10 s the rows say 1 cut and a 4 s still run from 6 s, a
        REVIEW when the limit is 4 s and a PASS under the default of 6 s; the frames were read once for all rows; no frames at all is a FLAG on MO-0."""
        change = [2.0] * 20 + [1.0] * 40 + [0.0] * 40
        change[50] = 40.0
        meter = FakeMeter(luma=([100.0] * 100, change))
        got = rows(meter, profile=ReviewProfile(max_still_seconds=4))
        self.assertTrue(got["MO-8"].value.startswith("1 cuts"))
        self.assertEqual((got["MO-10"].verdict, got["MO-10"].value), ("REVIEW", "6 s, 4 s"))
        self.assertEqual(rows(FakeMeter(luma=([100.0] * 100, change)))["MO-10"].verdict, "PASS")
        self.assertEqual(meter.asked.count("luma"), 1)
        self.assertEqual(rows(FakeMeter(luma=([], [])))["MO-0"].verdict, "FLAG")

    def test_subtitle_rows_appear_only_with_cues_and_report_the_numbers_of_the_bad_cues(self):
        """VK-26 (TX-1 to TX-4): without cues there is no TX row; with a cue of 25 characters in 1 s, TX-1 is a REVIEW naming cue 1; a last cue ending after the video
        is a FLAG on TX-4."""
        self.assertFalse([r for r in MeterVideoChecks(FakeMeter()).rows(PATH, 10.0, 10.0) if r.id.startswith("TX")])
        got = rows(FakeMeter(), cues=[SubtitleLine(0.0, 1.0, ("a" * 25,)), SubtitleLine(2.0, 11.0, ("fine",))])
        self.assertEqual((got["TX-1"].verdict, got["TX-4"].verdict), ("REVIEW", "FLAG"))
        self.assertIn("(1, 25.0)", got["TX-1"].value)
        self.assertEqual(rows(FakeMeter(), cues=[SubtitleLine(0.0, 3.0, ("a short line",))])["TX-3"].verdict, "PASS")
        self.assertEqual(rows(FakeMeter(), cues=[])["TX-4"].verdict, "FLAG")


class TestContactSheets(unittest.TestCase):
    def test_a_73_second_video_gives_seven_sheets_with_every_second_on_one_tile(self):
        """VK-27: one frame per second of a 73 s video, 4 columns of 270 px tiles and 12 tiles to a page make 7 sheets (six full, one with 1 tile); every second asked for
        is grabbed once and in order."""
        grabber, times = FakeGrabber(), [float(i) for i in range(73)]
        with tempfile.TemporaryDirectory() as tmp:
            pages = GridSheetMaker(grabber).make(PATH, times, Path(tmp)).pages
            sizes = []
            for p in pages:
                with Image.open(p) as im:
                    sizes.append(im.size)
        self.assertEqual([p.name for p in pages], [f"sheet_0{k}.png" for k in range(1, 8)])
        self.assertEqual(grabber.seconds, times)
        self.assertEqual({s[0] for s in sizes}, {4 * 270})
        self.assertEqual([s[1] for s in sizes], [3 * (540 + 18)] * 6 + [540 + 18])

    def test_each_tile_sits_in_its_place_and_carries_its_second(self):
        """VK-27: tile j of a page is at column j % 4 and row j // 4 under a label strip: the grey level of the tile (the second x 3 in the fake) is found there,
        and the label strip is not the tile's colour."""
        with tempfile.TemporaryDirectory() as tmp:
            with Image.open(GridSheetMaker(FakeGrabber(), tile=20, columns=3, per_sheet=6).make(PATH, [10.0, 20.0, 30.0, 40.0, 50.0], Path(tmp)).pages[0]) as opened:
                page = opened.copy()
        for j, second in enumerate([10, 20, 30, 40, 50]):
            x, y = (j % 3) * 20 + 10, (j // 3) * (40 + 18) + 18 + 20
            self.assertEqual(page.getpixel((x, y)), (second * 3,) * 3)
        self.assertEqual(page.getpixel((19, 2)), (24, 24, 24))   # a corner of the label strip is dark grey

    def test_a_sheet_setting_below_one_is_refused(self):
        """VK-27: a tile width, column count or page size under 1 is a ValueError at construction."""
        for kw in ({"tile": 0}, {"columns": 0}, {"per_sheet": 0}):
            with self.assertRaises(ValueError):
                GridSheetMaker(FakeGrabber(), **kw)

    def test_regression_a_second_without_a_frame_is_skipped_and_listed_not_fatal(self):
        """VK-27: a video whose audio is longer than its picture has seconds with no frame (review of EPIC-009S and T, 2026-11-12: the whole review aborted); the sheet is
        made from the frames there are and the missing seconds are listed."""
        grabber = FakeGrabber(fail_at={3.0, 4.0})
        with tempfile.TemporaryDirectory() as tmp:
            result = GridSheetMaker(grabber, per_sheet=4).make(PATH, [float(i) for i in range(5)], Path(tmp))
        self.assertEqual((len(result.pages), result.skipped), (1, (3.0, 4.0)))


class TestReviewFindings(unittest.TestCase):
    """Gaps found by the independent review of tasks S and T (D-070, 2026-11-12)."""

    def test_a_silence_that_ends_just_before_the_end_is_the_end_card_and_one_that_ends_earlier_is_inside_the_speech(self):
        """VK-26 (AU-4): a silence ending at 9.95 s of a 10 s video is the closing silence (PASS); one ending at 9.8 s is inside the speech (REVIEW)."""
        self.assertEqual(rows(FakeMeter(silence=[(8.9, 9.95)]))["AU-4"].verdict, "PASS")
        self.assertEqual(rows(FakeMeter(silence=[(8.9, 9.8)]))["AU-4"].verdict, "REVIEW")

    def test_swings_in_the_same_direction_are_not_a_flash(self):
        """VK-26 (VI-3): luma that jumps up again and again (a fast fade-in staircase) has many swings but none opposite to another, so it is not flagged; the same count of
        alternating swings is."""
        rising = [0, 40, 80, 120, 160, 200, 240] * 1
        flashing = [0, 100, 0, 100, 0, 100, 0]
        self.assertEqual(rows(FakeMeter(luma=(rising, [1.0] * 7)), fps=7.0, profile=ReviewProfile(flash_flips=3))["VI-3"].verdict, "PASS")
        self.assertEqual(rows(FakeMeter(luma=(flashing, [1.0] * 7)), fps=7.0, profile=ReviewProfile(flash_flips=3))["VI-3"].verdict, "FLAG")

    def test_a_frame_rate_that_is_not_positive_is_an_error_naming_the_file(self):
        """VK-26: fps 0 or NaN from a stream with no rate is a VidkitError that names the file (it was a ZeroDivisionError)."""
        from vidkit.core import VidkitError
        for fps in (0.0, -1.0, float("nan")):
            with self.assertRaises(VidkitError) as cm:
                MeterVideoChecks(FakeMeter()).rows(PATH, 10.0, fps)
            self.assertIn("v.mp4", str(cm.exception))

    def test_a_video_with_no_audio_flags_every_audio_row_and_never_passes_the_silence_rows(self):
        """VK-26 (AU-1 to AU-5): no loudness and no silence found means no audio stream: all audio rows are FLAG with the value `no audio stream` (the silence rows
        used to PASS)."""
        got = rows(FakeMeter(Levels(None, None, None)))
        self.assertEqual({got[i].verdict for i in ("AU-1", "AU-2", "AU-4", "AU-5")}, {"FLAG"})
        self.assertEqual(got["AU-4"].value, "no audio stream")
        self.assertEqual(got["AU-3"].verdict, "INFO")


class TestTileFromFramesInHand(unittest.TestCase):
    # SHA-256 (first 16 hex) of the pixels of each page, recorded from `GridSheetMaker.make` before `tile` existed (commit 5c2a3214, FakeGrabber)
    RECORDED = {
        "default": (None, [float(i) for i in range(30)], ["7bc79830ce3bd953", "3ddde096a2496ffc", "d3b163ec20879916"]),
        "small": (dict(tile=20, columns=2, per_sheet=3), [1.0, 2.0, 3.0, 4.0], ["63ce73a313a8e4bf", "c3139a07bf579c5c"]),
    }

    def test_review_sheets_keep_the_pixels_they_had_before_tile_existed(self):
        """VK-106: the pages `make` writes today have the pixels recorded from the code before this change (two layouts), so a `video-review` sheet did not change."""
        import hashlib
        for name, (kw, times, recorded) in self.RECORDED.items():
            with self.subTest(name), tempfile.TemporaryDirectory() as d:
                pages = GridSheetMaker(FakeGrabber(), **(kw or {})).make(PATH, times, Path(d)).pages
                got = []
                for page in pages:
                    with Image.open(page) as im:
                        got.append(hashlib.sha256(im.convert("RGB").tobytes()).hexdigest()[:16])
                self.assertEqual(got, recorded)

    def test_tile_labels_each_frame_as_given(self):
        """VK-106: `tile` writes the label it is given: the same frames under another label make another page."""
        frames = [(f"{t:.1f}s", FakeGrabber().grab(PATH, t, 20)) for t in (1.0, 2.0)]
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            one = GridSheetMaker(None, tile=20, columns=2).tile(frames, Path(a)).pages[0].read_bytes()
            two = GridSheetMaker(None, tile=20, columns=2).tile([("1.0s SC-1", frames[0][1]), frames[1]], Path(b)).pages[0].read_bytes()
        self.assertNotEqual(one, two)
