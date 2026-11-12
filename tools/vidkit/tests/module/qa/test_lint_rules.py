import unittest

from PIL import Image

from tests.fakes.doubles import make_ctx, make_picture
from vidkit.core import Composition, PillowFrameBlender, Rect, SmoothStep
from vidkit.fx import ImageLayer, MicroPush, SoftOpen, SourceLineLayer, TextLayer
from vidkit.qa import RuleLinter, SourceLineRule, StillnessRule, TextOverlapRule, TransitionFloorRule, UnknownLayerRule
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
