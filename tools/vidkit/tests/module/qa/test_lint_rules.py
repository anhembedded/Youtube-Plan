import unittest

from PIL import Image

from tests.fakes.doubles import make_ctx, make_picture
from vidkit.core import Composition, Picture, PillowFrameBlender, Rect, SmoothStep
from vidkit.fx import FootageLayer, ImageLayer, Loupe, MapPlate, MicroPush, SoftOpen, SourceLineLayer, SourceTag, TextLayer
from vidkit.qa import (
    AiDisclosureRule, AspectRatioRule, FootageFitRule, MapContentRule, RuleLinter,
    SourceLineRule, StillnessRule, TextOverlapRule, TransitionFloorRule, UnknownLayerRule
)
from vidkit.scene import Crossfade, FnLayer, Join, LayeredScene, SequentialScene, Slot

COMP = Composition(270, 480, 10, 8.0)
PIC = make_picture()


def scene(layers, comp=COMP, name="SC-1"):
    return LayeredScene(name, comp, tuple(layers))


def image(span, push=0.03, source="The Met"):
    return ImageLayer(PIC, span, source, MicroPush(push))


class TestStillness(unittest.TestCase):
    def test_a_still_picture_longer_than_the_limit_is_reported_with_scene_and_second(self):
        """VK-15, VK-28: a 4 s still picture in a 6 s scene gives one finding that names the scene and the second the stillness starts."""
        s = scene([image((0.0, 2.0)), image((2.0, 6.0), push=0.0)], Composition(270, 480, 10, 6.0))
        found = StillnessRule(2.5).check(s)
        self.assertEqual([(f.code, f.scene, round(f.second, 1)) for f in found], [("LINT-STILL", "SC-1", 2.0)])
        self.assertIn("4.0 s", found[0].message)

    def test_moving_pictures_and_a_raised_limit_are_clean(self):
        """VK-15: the same timeline with a moving picture is clean, and so is the still one when the profile allows 5 s."""
        moving = scene([image((0.0, 6.0))], Composition(270, 480, 10, 6.0))
        still = scene([image((0.0, 6.0), push=0.0)], Composition(270, 480, 10, 6.0))
        self.assertEqual(StillnessRule(2.5).check(moving), [])
        self.assertEqual(StillnessRule(7.0).check(still), [])
        self.assertEqual(len(StillnessRule(2.5).check(still)), 1)

    def test_an_end_card_after_ignore_from_may_stand_still(self):
        """VK-15: stillness after `ignore_from` (a card meant to stand still) is not reported; before it, it is."""
        s = scene([image((0.0, 4.0)), image((4.0, 8.0), push=0.0)])
        self.assertEqual(StillnessRule(2.5, ignore_from=4.0).check(s), [])
        self.assertEqual(len(StillnessRule(2.5).check(s)), 1)

    def test_stillness_is_found_inside_a_sequence_at_the_video_second(self):
        """VK-15, VK-28: in a sequence the second is the video second (the second scene starts at 3 s), and the finding names that scene."""
        a = scene([image((0.0, 3.0))], Composition(270, 480, 10, 3.0), "A")
        b = scene([image((0.0, 4.0), push=0.0)], Composition(270, 480, 10, 4.0), "B")
        seq = SequentialScene("Q", Composition(270, 480, 10, 7.0), [a, b], [Slot(0, 30), Slot(30, 40)], [Join(0)], None)
        found = StillnessRule(2.5).check(seq)
        self.assertEqual([(f.scene, round(f.second, 1)) for f in found], [("B", 3.0)])


class TestSourceLine(unittest.TestCase):
    def test_an_image_without_a_source_line_is_reported_in_a_sequence_too(self):
        """VK-16: the rule sees layers inside a sequence (`placed_layers`): scene B has an image with no source line, A is fine."""
        a = scene([image((0.0, 3.0)), SourceLineLayer("The Met", (0.0, 3.0))], Composition(270, 480, 10, 3.0), "A")
        b = scene([image((0.0, 3.0))], Composition(270, 480, 10, 3.0), "B")
        seq = SequentialScene("Q", Composition(270, 480, 10, 6.0), [a, b], [Slot(0, 30), Slot(30, 30)], [Join(0)], None)
        found = SourceLineRule().check(seq)
        self.assertEqual([(f.scene, round(f.second, 1)) for f in found], [("B", 3.0)])      # the video second, not the scene second

    def test_a_source_line_of_the_next_scene_does_not_cover_the_picture(self):
        """VK-16: a source line shown in the next scene (later in the video) does not cover the picture of the first. (The `same scene` clause of the rule
        is a guard for joins that overlap two scenes; scenes are disjoint in time otherwise, so a test cannot tell it from the time check.)"""
        a = scene([image((0.0, 3.0))], Composition(270, 480, 10, 3.0), "A")
        b = scene([SourceLineLayer("The Met", (0.0, 3.0))], Composition(270, 480, 10, 3.0), "B")
        seq = SequentialScene("Q", Composition(270, 480, 10, 6.0), [a, b], [Slot(0, 30), Slot(30, 30)], [Join(0)], None)
        self.assertEqual(len(SourceLineRule().check(seq)), 1)

    def test_a_source_tag_covering_the_picture_satisfies_the_rule(self):
        """VK-16, VK-70: an FX-19 source tag card covering the picture satisfies the source requirement."""
        s = scene([image((0.0, 3.0)), SourceTag("photo", "NHHC", (0.0, 3.0))], Composition(270, 480, 10, 3.0))
        self.assertEqual(SourceLineRule().check(s), [])


class TestOverlap(unittest.TestCase):
    def test_two_texts_on_top_of_each_other_are_reported_once_with_the_second(self):
        """VK-08: two captions at the same place overlap: one finding naming both texts, the scene and the second it starts; texts that do not overlap
        (the title and the source line) are clean."""
        ctx = make_ctx()
        clean = scene([TextLayer("Hello", (0.0, 4.0)), SourceLineLayer("The Met", (0.0, 4.0))])
        self.assertEqual(TextOverlapRule(ctx).check(clean), [])
        clash = scene([TextLayer("Hello", (0.0, 4.0)), TextLayer("World", (1.0, 3.0))])
        found = TextOverlapRule(ctx).check(clash)
        self.assertEqual([(f.code, f.scene, f.second) for f in found], [("LINT-OVERLAP", "SC-1", 1.0)])
        self.assertIn("'Hello'", found[0].message)

    def test_a_text_over_the_subtitle_band_is_reported(self):
        """VK-08: a layer whose ink touches the subtitle band of the profile is a finding; with no band configured it is clean."""
        ctx = make_ctx()
        s = scene([TextLayer("Hello", (0.0, 4.0))])
        self.assertEqual(TextOverlapRule(ctx).check(s), [])
        found = TextOverlapRule(ctx, band=Rect(0, 0, 270, 480)).check(s)
        self.assertEqual([f.message for f in found], ["'Hello' covers the subtitle band"])


class TestFloorAndUnknown(unittest.TestCase):
    def test_a_soft_open_floor_below_the_limit_is_reported(self):
        """VK-28: a join whose transition dims to luma 10 is a finding when the floor is 26; a crossfade (never darker than its inputs) and a floor of 30
        are clean."""
        a = scene([image((0.0, 3.0))], Composition(270, 480, 10, 3.0), "A")
        b = scene([image((0.0, 3.0))], Composition(270, 480, 10, 3.0), "B")

        def seq(transition):
            return SequentialScene("Q", Composition(270, 480, 10, 6.0), [a, b], [Slot(0, 30), Slot(30, 30)], [Join(5, transition)], SmoothStep())
        rule = TransitionFloorRule(26)
        self.assertEqual(len(rule.check(seq(SoftOpen(PillowFrameBlender(), floor=(10, 10, 10))))), 1)
        self.assertEqual(rule.check(seq(SoftOpen(PillowFrameBlender(), floor=(30, 30, 30)))), [])
        self.assertEqual(rule.check(seq(Crossfade(PillowFrameBlender()))), [])

    def test_a_legacy_layer_is_a_warning_not_an_error(self):
        """A wrapped old function hides its content: one warning (not an error) naming the scene."""
        s = scene([FnLayer(lambda t: Image.new("RGB", (270, 480)), (0.0, 4.0))])
        found = UnknownLayerRule().check(s)
        self.assertEqual([(f.code, f.severity, f.scene) for f in found], [("LINT-UNKNOWN", "warning", "SC-1")])

    def test_the_linter_joins_the_findings_of_all_rules(self):
        """VK-28: one run reports every kind of problem of a bad timeline at once (still picture, missing source line)."""
        bad = scene([image((0.0, 6.0), push=0.0, source="")], Composition(270, 480, 10, 6.0))
        found = RuleLinter((SourceLineRule(), StillnessRule(2.5), UnknownLayerRule())).run(bad)
        self.assertEqual(sorted({f.code for f in found}), ["LINT-SOURCE-LINE", "LINT-STILL"])


class Tracking(TextLayer):
    """A text whose ink moves with the scene time, so a wrong video-to-scene time conversion shows."""

    def bounds(self, t, ctx, size):
        return Rect(10 + 100 * t, 200, 60 + 100 * t, 230)


class TestReviewFindings(unittest.TestCase):
    def test_a_stillness_of_exactly_the_limit_is_not_a_finding_whatever_the_float_rounding(self):
        """VK-15 (review 2026-11-12): 2.5 s of stillness with a limit of 2.5 s is clean, also when the frame times add up to 2.5000000000000004 (57 frames
        at 30 fps then a moving layer at 2.5 s); 2.6 s is reported."""
        comp = Composition(270, 480, 30, 5.0)
        a = scene([image((0.0, 1.9), push=0.0)], Composition(270, 480, 30, 1.9), "A")
        exact = scene([image((0.0, 1.0)), image((3.5, 5.0))], comp)
        self.assertEqual(StillnessRule(2.5).check(exact), [])
        seq = SequentialScene("Q", Composition(270, 480, 30, 4.4), [a, scene([image((0.0, 2.5))], Composition(270, 480, 30, 2.5), "B")],
                              [Slot(0, 57), Slot(57, 75)], [Join(0)], None)
        self.assertEqual(StillnessRule(1.9, ignore_from=None).check(seq), [])
        longer = scene([image((0.0, 1.0)), image((3.6, 5.0))], comp)
        self.assertEqual(len(StillnessRule(2.5).check(longer)), 1)

    def test_a_zero_length_moving_layer_does_not_split_a_still_stretch(self):
        """VK-15: a moving layer with an empty span (start = end) is not a moment of motion; the 8 s still stretch is one finding."""
        from tests.fakes.doubles import FakeLayer
        empty_moving = type("EmptyMoving", (FakeLayer,), {"moving": True})((5.0, 5.0))
        s = scene([image((0.0, 1.0)), image((1.0, 9.0), push=0.0), empty_moving, image((9.0, 10.0))], Composition(270, 480, 10, 10.0))
        self.assertEqual(len(StillnessRule(5.0).check(s)), 1)

    def test_a_layer_that_hides_its_content_counts_as_moving_and_a_gap_is_clipped_to_the_video(self):
        """VK-15: a legacy layer (known = False) over a still stretch silences the rule (it is reported by the unknown-layer rule instead); a layer placed
        beyond the end of the video does not stretch the reported gap past the video's length."""
        legacy = scene([image((0.0, 1.0)), FnLayer(lambda t: Image.new("RGB", (270, 480)), (1.0, 6.0))], Composition(270, 480, 10, 6.0))
        self.assertEqual(StillnessRule(2.5).check(legacy), [])
        beyond = scene([image((0.0, 1.0)), image((20.0, 21.0))], Composition(270, 480, 10, 6.0))
        found = StillnessRule(2.5).check(beyond)
        self.assertEqual(len(found), 1)
        self.assertIn("(5.0 s", found[0].message)

    def test_a_short_text_is_not_missed_and_is_reported_at_the_second_it_appears(self):
        """VK-08: a 0.15 s text over a long one is found even with a coarse step (it is sampled where it appears); the finding's second is that moment."""
        ctx = make_ctx()
        s = scene([TextLayer("Hello", (0.0, 4.0)), TextLayer("World", (1.05, 1.2))])
        for step in (0.25, 5.0):
            found = TextOverlapRule(ctx, step=step).check(s)
            self.assertEqual([round(f.second, 2) for f in found], [1.05], step)

    def test_text_overlap_converts_video_seconds_to_scene_seconds_and_sees_source_lines(self):
        """VK-08: in a sequence the ink is asked for at the scene's own second (the second scene starts at 3 s); a source line counts as text; a text that
        ended is not drawn; the band is only a finding when it is touched."""
        ctx = make_ctx()
        a = scene([Tracking("A", (0.0, 3.0))], Composition(270, 480, 10, 3.0), "A")
        b = scene([Tracking("B", (0.0, 3.0)), SourceLineLayer("The Met", (0.0, 3.0))], Composition(270, 480, 10, 3.0), "B")
        seq = SequentialScene("Q", Composition(270, 480, 10, 6.0), [a, b], [Slot(0, 30), Slot(30, 30)], [Join(0)], None)
        band = Rect(0, 0, 270, 50)                                    # the source line sits at the top (theme source_y), the tracking text in the middle
        found = TextOverlapRule(ctx, step=0.5, band=band).check(seq)
        self.assertEqual([f.message for f in found], ["'The Met' covers the subtitle band"])
        far = TextOverlapRule(ctx, step=0.5, band=Rect(0, 100, 10, 110)).check(seq)
        self.assertEqual(far, [])
        overlap = scene([TextLayer("Hello", (0.0, 1.0)), TextLayer("World", (1.0, 2.0))], Composition(270, 480, 10, 2.0))
        self.assertEqual(TextOverlapRule(ctx, step=0.5).check(overlap), [])        # the first ended exactly when the second starts

    def test_a_source_line_covering_only_part_of_the_picture_is_reported(self):
        """VK-16: the source line must cover the picture's whole span: a line for 0 to 2 s under a picture shown 0 to 4 s is a finding."""
        s = scene([image((0.0, 4.0)), SourceLineLayer("The Met", (0.0, 2.0))], Composition(270, 480, 10, 4.0))
        self.assertEqual(len(SourceLineRule().check(s)), 1)
        whole = scene([image((0.0, 4.0)), SourceLineLayer("The Met", (0.0, 4.0))], Composition(270, 480, 10, 4.0))
        self.assertEqual(SourceLineRule().check(whole), [])

    def test_the_luma_of_the_floor_uses_the_perceptual_weights_and_the_limit_is_inclusive(self):
        """VK-28: a red floor (200, 0, 0) has luma 59.8 (not the plain mean 66.7), so a limit of 60 reports it and 59 does not; a limit equal to the luma is
        clean; a hard cut (0 frames) with a black floor is not a finding because its transition never runs."""
        a = scene([image((0.0, 3.0))], Composition(270, 480, 10, 3.0), "A")
        b = scene([image((0.0, 3.0))], Composition(270, 480, 10, 3.0), "B")

        def seq(join):
            return SequentialScene("Q", Composition(270, 480, 10, 6.0), [a, b], [Slot(0, 30), Slot(30, 30)], [join], SmoothStep())
        red = Join(5, SoftOpen(PillowFrameBlender(), floor=(200, 0, 0)))
        self.assertEqual(len(TransitionFloorRule(60).check(seq(red))), 1)
        self.assertEqual(TransitionFloorRule(59).check(seq(red)), [])
        self.assertEqual(TransitionFloorRule(red.transition.min_luma).check(seq(red)), [])
        self.assertEqual(TransitionFloorRule(26).check(seq(Join(0, SoftOpen(PillowFrameBlender(), floor=(0, 0, 0))))), [])

    def test_the_ink_of_a_later_scene_is_asked_for_at_the_scene_second(self):
        """VK-08: the text of the second scene (starting at video second 3) is at x 10 to 60 at its own second 0; a band at x 0 to 100 touches it only if
        the rule asks for scene second 0, not video second 3 (where the text would be at x 310)."""
        a = scene([image((0.0, 3.0))], Composition(270, 480, 10, 3.0), "A")
        b = scene([Tracking("B", (0.0, 3.0))], Composition(270, 480, 10, 3.0), "B")
        seq = SequentialScene("Q", Composition(270, 480, 10, 6.0), [a, b], [Slot(0, 30), Slot(30, 30)], [Join(0)], None)
        found = TextOverlapRule(make_ctx(), step=1.0, band=Rect(0, 200, 100, 230)).check(seq)
        self.assertEqual([(f.scene, f.second) for f in found], [("B", 3.0)])


class TestJoinOverlap(unittest.TestCase):
    def test_texts_of_two_scenes_in_a_join_are_not_an_overlap_but_texts_of_one_scene_are(self):
        """VK-08: while a join dissolves scene A into scene B their texts are both on the frame and that is not a finding (found on video 07); two texts of one
        scene at the same place still are."""
        ctx = make_ctx()
        a = scene([TextLayer("First scene", (0.0, 3.5))], Composition(270, 480, 10, 3.0), "A")
        b = scene([TextLayer("Second scene", (0.0, 3.0))], Composition(270, 480, 10, 3.0), "B")
        joined = SequentialScene("Q", Composition(270, 480, 10, 6.0), [a, b], [Slot(0, 30), Slot(30, 30)], [Join(5, Crossfade(PillowFrameBlender()))], SmoothStep())
        self.assertEqual(TextOverlapRule(ctx, step=0.25).check(joined), [])
        clash = scene([TextLayer("First", (0.0, 4.0)), TextLayer("Second", (1.0, 3.0))], Composition(270, 480, 10, 4.0), "C")
        self.assertEqual(len(TextOverlapRule(ctx).check(clash)), 1)


class TestStillnessWithSubtitles(unittest.TestCase):
    def test_regression_a_still_picture_under_subtitles_is_still_reported(self):
        """VK-15, VK-28: subtitles (FX-14) are on every scene of a built video; words appearing are not picture motion, so a 4 s still picture under them is
        reported (the review of tasks P, Q, R found the lint could never fire in a real video build)."""
        from vidkit.fx import SubtitleLayer
        s = scene([image((0.0, 6.0), push=0.0), SubtitleLayer([(0.0, 6.0, "talking all the time")], (0.0, 7.0))], Composition(270, 480, 10, 6.0))
        self.assertEqual([f.code for f in StillnessRule(2.5).check(s)], ["LINT-STILL"])


class TestAspectRatioRule(unittest.TestCase):
    def test_portrait_picture_in_landscape_comp_is_reported(self):
        portrait_pic = Picture(Image.new("RGBA", (200, 400)), (0, 0, 0))
        s = scene([ImageLayer(portrait_pic, (0.0, 4.0), "test")], Composition(480, 270, 10, 4.0))
        found = AspectRatioRule().check(s)
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].code, "LINT-ASPECT")
        self.assertIn("pillarbox", found[0].message)

    def test_landscape_picture_in_landscape_comp_is_clean(self):
        land_pic = Picture(Image.new("RGBA", (400, 200)), (0, 0, 0))
        s = scene([ImageLayer(land_pic, (0.0, 4.0), "test")], Composition(480, 270, 10, 4.0))
        self.assertEqual(AspectRatioRule().check(s), [])

    def test_portrait_comp_allows_portrait_picture(self):
        portrait_pic = Picture(Image.new("RGBA", (200, 400)), (0, 0, 0))
        s = scene([ImageLayer(portrait_pic, (0.0, 4.0), "test")], Composition(270, 480, 10, 4.0))
        self.assertEqual(AspectRatioRule().check(s), [])


class TestMapContentRule(unittest.TestCase):
    def test_regression_static_orientation_map_has_context(self):
        """VK-28, D-169 (2026-11-27): a static map with its own title and labels is not empty."""
        plate = MapPlate((0.0, 8.0), (103.0, 108.0, 17.0, 21.0), title="Two observation points",
                         places=[("North site", 104.0, 20.0), ("South site", 106.0, 18.0)])
        s = scene([plate], Composition(480, 270, 10, 8.0))
        self.assertFalse(plate.moving)
        self.assertEqual(MapContentRule().check(s), [])

    def test_empty_map_longer_than_three_seconds_is_reported(self):
        plate = MapPlate((0.0, 4.0), (103.0, 108.0, 17.0, 21.0), title="Empty")
        s = scene([plate], Composition(480, 270, 10, 4.0))
        found = MapContentRule().check(s)
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].code, "LINT-MAP-EMPTY")

    def test_bare_place_pins_without_purpose_are_reported(self):
        plate = MapPlate((0.0, 8.0), (103.0, 108.0, 17.0, 21.0), places=[("Site", 104.0, 20.0)])
        s = scene([plate], Composition(480, 270, 10, 8.0))
        self.assertEqual([finding.code for finding in MapContentRule().check(s)], ["LINT-MAP-EMPTY"])

    def test_titled_map_requires_nonblank_labels_or_explanatory_text(self):
        for subtitle, expected in (("", ["LINT-MAP-EMPTY"]), ("North of the estuary", [])):
            with self.subTest(subtitle=subtitle):
                plate = MapPlate((0.0, 8.0), (103.0, 108.0, 17.0, 21.0), title="Orientation",
                                 subtitle=subtitle, places=[("  ", 104.0, 20.0)])
                s = scene([plate], Composition(480, 270, 10, 8.0))
                self.assertEqual([finding.code for finding in MapContentRule().check(s)], expected)

    def test_map_with_route_or_cards_is_clean(self):
        with_route = MapPlate((0.0, 4.0), (103.0, 108.0, 17.0, 21.0), route=[(104.0, 18.0), (106.0, 19.0)])
        self.assertEqual(MapContentRule().check(scene([with_route], Composition(480, 270, 10, 4.0))), [])

        empty_plate = MapPlate((0.0, 4.0), (103.0, 108.0, 17.0, 21.0))
        with_card = scene([empty_plate, SourceTag("photo", "Test card", (0.0, 4.0))], Composition(480, 270, 10, 4.0))
        self.assertEqual(MapContentRule().check(with_card), [])

    def test_short_map_is_clean(self):
        short_plate = MapPlate((0.0, 2.5), (103.0, 108.0, 17.0, 21.0))
        self.assertEqual(MapContentRule().check(scene([short_plate], Composition(480, 270, 10, 2.5))), [])


class TestAiDisclosureRule(unittest.TestCase):
    def test_ai_picture_without_disclosure_tag_is_reported(self):
        ai_pic = Picture(Image.new("RGBA", (400, 200)), (0, 0, 0), path="VA-81_ai-patrol.jpg")
        s = scene([ImageLayer(ai_pic, (0.0, 4.0), "AI art")], Composition(480, 270, 10, 4.0))
        found = AiDisclosureRule().check(s)
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].code, "LINT-AI-DISCLOSURE")

    def test_ai_picture_with_invalid_tag_is_reported(self):
        ai_pic = Picture(Image.new("RGBA", (400, 200)), (0, 0, 0), path="VA-81_ai-patrol.jpg")
        tag = SourceTag("photo", "Historical archive NARA", (0.0, 4.0))
        s = scene([ImageLayer(ai_pic, (0.0, 4.0), "AI art"), tag], Composition(480, 270, 10, 4.0))
        found = AiDisclosureRule().check(s)
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].code, "LINT-AI-DISCLOSURE")

    def test_ai_picture_with_valid_tag_is_clean(self):
        ai_pic = Picture(Image.new("RGBA", (400, 200)), (0, 0, 0), path="VA-81_ai-patrol.jpg")
        tag = SourceTag("photo", "Illustrative, not archival photo", (0.0, 4.0))
        s = scene([ImageLayer(ai_pic, (0.0, 4.0), "AI art"), tag], Composition(480, 270, 10, 4.0))
        self.assertEqual(AiDisclosureRule().check(s), [])


class TestExtendedOverlapRule(unittest.TestCase):
    def test_loupe_inset_overlapping_text_is_reported(self):
        ctx = make_ctx()
        loupe = Loupe(None, None, None, (0.1, 0.1, 0.2, 0.2), (0.0, 4.0), anchor=(0.5, 0.5), size=0.4)
        # Text layer at center of frame
        class CenterText(TextLayer):
            def bounds(self, t, ctx, size):
                w, h = size
                return Rect(w * 0.45, h * 0.45, w * 0.55, h * 0.55)
        s = scene([loupe, CenterText("Center text", (0.0, 4.0))])
        found = TextOverlapRule(ctx).check(s)
        self.assertTrue(any("loupe inset" in f.message for f in found))


class TestFootageFitRule(unittest.TestCase):
    def test_footage_fit_rule_rejects_cover_when_contain_required(self):
        """VK-84: FootageFitRule flags FX-17 with fit='cover' and passes fit='contain'."""
        bad = FootageLayer(None, None, "NARA", (0.0, 4.0), fit="cover")
        good = FootageLayer(None, None, "NARA", (0.0, 4.0), fit="contain")
        found = FootageFitRule("contain").check(scene([bad], Composition(1920, 1080, 30, 4.0)))
        self.assertEqual([(f.code, f.severity) for f in found], [("LINT-FOOTAGE-FIT", "warning")])
        self.assertEqual(FootageFitRule("contain").check(scene([good], Composition(1920, 1080, 30, 4.0))), [])


