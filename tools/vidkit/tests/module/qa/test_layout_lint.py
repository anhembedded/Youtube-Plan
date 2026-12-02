"""Module tests for the layout lint rules: `LINT-SUBJECT`, `LINT-SAFE-AREA`, `LINT-CONTRAST`, `LINT-GLYPH` (D-191 3.3, VK-108)."""
from __future__ import annotations

import unittest
from types import SimpleNamespace as NS
from unittest import mock

from PIL import Image, ImageDraw, ImageFont

from tests.fakes.doubles import make_ctx
from vidkit.core import Canvas, Composition, Picture, Rect, Span
from vidkit.fx import ImageLayer, MicroPush, SubtitleLayer, TextLayer
from vidkit.project import LintSettings, NichePack
from vidkit.project.impl.video_build_cli import lint_rules
from vidkit.qa import ContrastRule, GlyphRule, SafeAreaRule, SubjectRule
from vidkit.qa.impl import glyph_rule
from vidkit.scene import Layer, LayerKind, LayeredScene

SIZE = (270, 480)
COMP = Composition(*SIZE, 10, 4.0)


def flat(colour: tuple[int, int, int]) -> ImageLayer:
    """A picture of one colour that fills the frame, without motion, as the bottom layer."""
    return ImageLayer(Picture(Image.new("RGBA", SIZE, colour + (255,)), colour), (0.0, 4.0), "x", MicroPush(0.0))


def scene(*layers) -> LayeredScene:
    return LayeredScene("SC-1", COMP, tuple(layers))


class Ink(Layer):
    """A block of 'letters' that is exactly where it says it is: a coloured rectangle with an optional outline, so a test knows what the rule should see."""
    kind, source = LayerKind.TEXT, ""

    def __init__(self, box, colour, outline=None, text="Ink", glyph_only=True, moving=False):
        self._box, self._colour, self._outline, self._text, self._glyph, self._moving = box, colour, outline, text, glyph_only, moving

    span = Span(0.0, 4.0)

    @property
    def text(self) -> str:
        return self._text

    @property
    def glyph_only(self) -> bool:
        return self._glyph

    def bounds(self, t, ctx, size):
        return Rect(*self._box)

    def footage_clips(self):
        return (NS(still_only=False),) if self._moving else ()

    def draw(self, canvas: Canvas, t, ctx) -> None:
        layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        if self._outline is not None:
            d.rectangle(tuple(v - 4 for v in self._box[:2]) + tuple(v + 4 for v in self._box[2:]), fill=self._outline + (255,))
        d.rectangle(self._box, fill=self._colour + (255,))
        canvas.composite(layer)


class TestSubjectRule(unittest.TestCase):
    def _scene(self, region):
        picture = ImageLayer(Picture(Image.new("RGBA", SIZE, (90, 90, 90, 255)), (90, 90, 90)), (0.0, 4.0), "x", MicroPush(0.0), subjects=(Rect(*region),))
        return scene(picture, Ink((20, 200, 120, 240), (255, 255, 255)))

    def test_text_over_the_subject_box_is_found_with_scene_second_pointer_and_fix(self):
        """VK-108: ink inside a `subjects` box is a finding with scene, second, pointer and fix."""
        s = self._scene((0, 150, 270, 300))
        ink = s.layers[1]
        (f,) = SubjectRule(make_ctx(), {id(ink): "scenes.json#/scenes/0/title"}).check(s)
        self.assertEqual((f.code, f.scene, f.second, f.pointer), ("LINT-SUBJECT", "SC-1", 0.0, "scenes.json#/scenes/0/title"))
        self.assertTrue(f.fix)

    def test_text_clear_of_the_box_and_a_scene_without_subjects_pass(self):
        """VK-108: the negative cases: a box elsewhere, and no box at all."""
        self.assertEqual(SubjectRule(make_ctx()).check(self._scene((0, 0, 270, 100))), [])
        self.assertEqual(SubjectRule(make_ctx()).check(scene(flat((90, 90, 90)), Ink((20, 200, 120, 240), (255, 255, 255)))), [])

    def test_a_burned_subtitle_is_not_a_text_to_move(self):
        """VK-108 (review of 2026-12-01): a subtitle layer over the subject box is not reported (its band is `LINT-OVERLAP`, and it has no `y` to move); a title over the same box still is."""
        picture = ImageLayer(Picture(Image.new("RGBA", SIZE, (90, 90, 90, 255)), (90, 90, 90)), (0.0, 4.0), "x", MicroPush(0.0), subjects=(Rect(0, 300, 270, 480),))
        subs = SubtitleLayer([(0.0, 4.0, "Hello there")], (0.0, 4.0), bottom=0.95)
        self.assertEqual(SubjectRule(make_ctx()).check(scene(picture, subs)), [])
        self.assertEqual(len(SubjectRule(make_ctx()).check(scene(picture, Ink((20, 330, 120, 370), (255, 255, 255))))), 1)

    def test_the_box_is_in_picture_pixels_after_the_crop(self):
        """VK-108: the region is in the coordinates of the picture the layer holds (the picture after `picture_tones` cropped it), mapped to the frame as the picture is fitted: a box over the left half of
        a cropped 135 x 240 picture lands on the left half of a 270 x 480 frame."""
        cropped = Picture(Image.new("RGBA", (135, 240), (90, 90, 90, 255)), (90, 90, 90))
        layer = ImageLayer(cropped, (0.0, 4.0), "x", MicroPush(0.0), subjects=(Rect(0, 0, 68, 240),))
        self.assertEqual(layer.protected_regions(0.0, SIZE), (Rect(0.0, 0.0, 136.0, 480.0),))


class TestSafeAreaRule(unittest.TestCase):
    def test_text_in_a_covered_strip_is_found_and_text_inside_passes(self):
        """VK-108: ink reaching into the top strip is a finding naming the strip; the same text lower down passes."""
        high = scene(flat((90, 90, 90)), Ink((20, 10, 120, 40), (255, 255, 255)))
        low = scene(flat((90, 90, 90)), Ink((20, 200, 120, 240), (255, 255, 255)))
        (f,) = SafeAreaRule(make_ctx(), {"top": 80}).check(high)
        self.assertEqual((f.code, f.scene), ("LINT-SAFE-AREA", "SC-1"))
        self.assertIn("top", f.message)
        self.assertTrue(f.fix)
        self.assertEqual(SafeAreaRule(make_ctx(), {"top": 80}).check(low), [])

    def test_subtitles_are_left_out_and_strips_scale_with_the_frame(self):
        """VK-108: a subtitle in the bottom strip is not reported (it has its own band); strips are in pixels of the reference frame (1080 wide): 400 px there is 100 px on this 270 wide frame (the strip
        starts at y = 380, the block ends at 340: clear), 700 px is 175 px (it starts at y = 305: the block is in it)."""
        subs = SubtitleLayer([(0.0, 4.0, "Hello there")], (0.0, 4.0), bottom=0.99)
        self.assertEqual(SafeAreaRule(make_ctx(), {"bottom": 700}).check(scene(flat((90, 90, 90)), subs)), [])
        block = scene(flat((90, 90, 90)), Ink((20, 300, 120, 340), (255, 255, 255)))
        self.assertEqual(SafeAreaRule(make_ctx(), {"bottom": 400}).check(block), [])
        self.assertEqual(len(SafeAreaRule(make_ctx(), {"bottom": 700}).check(block)), 1)

    def test_bad_limits_are_refused(self):
        """VK-108: an unknown side or a negative number is a `ValueError`."""
        for area in ({"middle": 5}, {"top": -1}):
            with self.assertRaises(ValueError):
                SafeAreaRule(make_ctx(), area)


class TestContrastRule(unittest.TestCase):
    BOX = (60, 200, 200, 240)

    def test_light_letters_on_a_light_picture_are_a_warning(self):
        """VK-108: white letters, no outline, on a near-white picture: low contrast, a warning with scene, second and fix."""
        (f,) = ContrastRule(make_ctx(), 4.5).check(scene(flat((235, 235, 235)), Ink(self.BOX, (255, 255, 255))))
        self.assertEqual((f.code, f.severity, f.scene), ("LINT-CONTRAST", "warning", "SC-1"))
        self.assertTrue(f.fix and f.second is not None)

    def test_white_letters_with_a_black_outline_on_a_light_picture_pass(self):
        """VK-108: the negative case the design names: an outline that separates the letters from the background."""
        self.assertEqual(ContrastRule(make_ctx(), 4.5).check(scene(flat((235, 235, 235)), Ink(self.BOX, (255, 255, 255), outline=(0, 0, 0)))), [])

    def test_big_letters_with_a_thin_outline_pass(self):
        """VK-108 (review of 2026-12-01): the outline test is about thickness, not a share of the pixels: a large white block with a 4 px outline on a light picture has an outline that is a small share of its
        solid pixels, and it passes because the outline separates it from the background."""
        self.assertEqual(ContrastRule(make_ctx(), 4.5).check(scene(flat((235, 235, 235)), Ink((20, 100, 250, 400), (255, 255, 255), outline=(0, 0, 0)))), [])
        self.assertEqual(len(ContrastRule(make_ctx(), 4.5).check(scene(flat((235, 235, 235)), Ink((20, 100, 250, 400), (255, 255, 255))))), 1)

    def test_dark_letters_on_a_light_picture_pass_and_the_limit_is_the_pack_s(self):
        """VK-108: dark on light passes at 4.5; the same text fails at a limit of 21 (the rule uses the pack's number)."""
        s = scene(flat((235, 235, 235)), Ink(self.BOX, (20, 20, 20)))
        self.assertEqual(ContrastRule(make_ctx(), 4.5).check(s), [])
        self.assertEqual(len(ContrastRule(make_ctx(), 21).check(s)), 1)

    def test_layers_with_their_own_panel_are_not_read(self):
        """VK-108: a layer that is not `glyph_only` (a card with a panel) is not checked, whatever its colours."""
        self.assertEqual(ContrastRule(make_ctx(), 4.5).check(scene(flat((235, 235, 235)), Ink(self.BOX, (255, 255, 255), glyph_only=False))), [])

    def test_a_moment_with_a_motion_layer_is_skipped_and_counted(self):
        """VK-108: lint runs before motions are drawn, so a text shown with a motion layer is skipped, and the count goes to the messages."""
        ctx = make_ctx()
        s = scene(flat((235, 235, 235)), Ink((0, 0, 10, 10), (0, 0, 0), glyph_only=False, moving=True), Ink(self.BOX, (255, 255, 255)))
        self.assertEqual(ContrastRule(ctx, 4.5).check(s), [])
        self.assertTrue(any("skipped" in m for m in ctx.reporter.infos))

    def test_a_subtitle_layer_is_read_at_a_moment_it_has_a_cue(self):
        """VK-108: a subtitle layer is checked at a moment with ink, not in a silence."""
        subs = SubtitleLayer([(1.0, 2.0, "Hello there")], (0.0, 4.0))
        self.assertEqual(len(ContrastRule(make_ctx(), 21).check(scene(flat((235, 235, 235)), subs))), 1)

    def test_bad_settings_are_refused(self):
        """VK-108: a limit at or below 0 is a `ValueError`."""
        with self.assertRaises(ValueError):
            ContrastRule(make_ctx(), 0)


class TestGlyphRule(unittest.TestCase):
    def _text_scene(self, text):
        return scene(flat((90, 90, 90)), TextLayer(text, (0.0, 4.0)))

    def test_a_character_no_font_has_is_a_warning_with_the_character_named(self):
        """VK-108: a CJK character in a title on a Latin font is a warning naming it; a layer of plain text passes."""
        (f,) = GlyphRule(make_ctx()).check(self._text_scene("Title 字"))
        self.assertEqual((f.code, f.severity, f.scene), ("LINT-GLYPH", "warning", "SC-1"))
        self.assertIn("U+5B57", f.message)
        self.assertEqual(GlyphRule(make_ctx()).check(self._text_scene("Plain title")), [])

    def test_diacritics_the_font_lacks_are_found(self):
        """VK-108: Vietnamese letters on a font without them (Pillow's built-in one): found; on a font with them: not."""
        found = GlyphRule(make_ctx()).check(self._text_scene("ỳ"))
        self.assertEqual(len(found), 1)

    def test_only_a_character_missing_from_every_face_is_reported(self):
        """VK-108: a character one face lacks is not reported while another face has it; with only the first face it is."""
        lacking, having = ImageFont.load_default(20), ImageFont.load_default(21)

        def bitmap(font, ch):
            return ((3, 3), b"notdef") if ch == glyph_rule.NOT_A_CHARACTER or font is lacking else ((3, 3), b"glyph")
        with mock.patch.object(glyph_rule, "_bitmap", side_effect=bitmap):
            self.assertEqual(glyph_rule.missing_chars("ỳ", (lacking, having))[0], set())
            self.assertEqual(glyph_rule.missing_chars("ỳ", (lacking,))[0], {"ỳ"})

    def test_text_of_a_motion_is_checked_with_its_va_id(self):
        """VK-108: the strings of `props` of a motion come in as `(VA id, text)` and the finding names the motion."""
        (f,) = GlyphRule(make_ctx(), (("VA-9", "stop 字"),)).check(scene(flat((90, 90, 90))))
        self.assertIn("VA-9", f.message)
        self.assertIsNone(f.scene)

    def test_a_face_that_cannot_be_checked_is_noted_not_reported(self):
        """VK-108: an empty missing box (or a bitmap font) cannot be compared: one line in the messages and no finding."""
        ctx = make_ctx()
        with mock.patch.object(glyph_rule, "_bitmap", return_value=((0, 0), b"")):
            self.assertEqual(GlyphRule(ctx).check(self._text_scene("Title 字")), [])
        self.assertTrue(any("cannot be checked" in m for m in ctx.reporter.infos))

    def test_missing_chars_helper_ignores_spaces(self):
        """VK-108: whitespace is never a missing character."""
        self.assertEqual(glyph_rule.missing_chars(" \n\t", (ImageFont.load_default(20),))[0], set())


class TestWiring(unittest.TestCase):
    def _names(self, lint: LintSettings) -> set[str]:
        return {type(r).__name__ for r in lint_rules(NichePack("T", lint=lint), None)}

    def test_safe_area_and_contrast_run_only_when_the_pack_declares_them(self):
        """VK-108: `lint.safe_area` and `lint.contrast` switch their rules on; without them they are not there; subject and glyph rules always are."""
        off = self._names(LintSettings())
        self.assertFalse({"SafeAreaRule", "ContrastRule"} & off)
        self.assertTrue({"SubjectRule", "GlyphRule"} <= off)
        on = self._names(LintSettings(safe_area={"top": 100}, contrast={"min": 4.5}))
        self.assertTrue({"SafeAreaRule", "ContrastRule"} <= on)


if __name__ == "__main__":
    unittest.main()
