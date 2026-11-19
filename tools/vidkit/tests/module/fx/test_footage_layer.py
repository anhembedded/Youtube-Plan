import unittest

from PIL import Image, ImageDraw

from tests.fakes.doubles import FakeFootageClip, flat_footage, make_ctx
from vidkit.core import PaddedLanczosSampler, PillowCanvas, VidkitError
from vidkit.fx import FootageLayer

RED, GREEN, BLUE = (200, 30, 30), (30, 200, 30), (30, 30, 200)
SIZE = (160, 90)            # 16:9 canvas for a 3:2 clip, so `cover` cuts rows and `contain` leaves bars on the sides


def layer(clip=None, span=(1.0, 2.0), **kw):
    return FootageLayer(clip or flat_footage([RED] * 4 + [GREEN] * 4 + [BLUE] * 4), PaddedLanczosSampler(), "NARA", span, **kw)


def colours(image):
    """The set of different colours of an RGB picture."""
    raw = image.tobytes()
    return {raw[i:i + 3] for i in range(0, len(raw), 3)}


def shot(fl, t, base=(10, 10, 10)):
    canvas = PillowCanvas(SIZE, base)
    fl.draw(canvas, t, make_ctx())
    return canvas.image.convert("RGB")


class TestFootageFrames(unittest.TestCase):
    def test_the_clip_frame_follows_time_from_the_start_of_the_span(self):
        """VK-63: frame `i` of the clip shows at `span[0] + i / (speed * fps)`: the first frame at the start of the span, then one frame each tenth of a second at 10 fps."""
        fl = layer()
        self.assertEqual([shot(fl, t).getpixel((80, 45)) for t in (1.0, 1.35, 1.45, 1.85)], [RED, RED, GREEN, BLUE])

    def test_speed_plays_the_clip_faster_or_slower(self):
        """VK-63: at speed 2 the clip frames pass twice as fast; at 0.5 each frame stays twice as long."""
        self.assertEqual([shot(layer(speed=2.0), t).getpixel((80, 45)) for t in (1.0, 1.15, 1.35)], [RED, RED, GREEN])
        self.assertEqual([shot(layer(speed=0.5), t).getpixel((80, 45)) for t in (1.0, 1.35, 1.45)], [RED, RED, RED])
        self.assertEqual(layer(speed=2.0).seconds_needed, 2.0)

    def test_past_the_last_frame_the_last_frame_stays(self):
        """VK-63: when the span outlasts the clip the last frame is held (the factory refuses such a span; the layer itself does not read past the run)."""
        self.assertEqual(shot(layer(span=(0.0, 5.0)), 4.0).getpixel((80, 45)), BLUE)

    def test_the_layer_covers_the_frame_with_its_whole_span(self):
        """VK-63, VK-15: it is an image layer that moves, so lint counts it a moving picture and asks for its source line."""
        fl = layer()
        from vidkit.core import Span
        self.assertEqual((fl.kind, fl.moving, fl.source, fl.fx_id, fl.span), ("image", True, "NARA", "FX-17", Span(1.0, 2.0)))


class TestFootageFit(unittest.TestCase):
    def test_cover_fills_the_frame_and_contain_leaves_black_bars(self):
        """VK-63: `cover` shows no bar anywhere; `contain` keeps the whole 3:2 picture inside the 16:9 frame, black at the sides."""
        covered, contained = shot(layer(fit="cover"), 1.0), shot(layer(fit="contain"), 1.0)
        self.assertEqual([covered.getpixel(p) for p in ((0, 0), (159, 0), (0, 89), (159, 89))], [RED] * 4)
        self.assertEqual((contained.getpixel((0, 45)), contained.getpixel((159, 45)), contained.getpixel((80, 45))), ((0, 0, 0), (0, 0, 0), RED))

    def test_focus_chooses_which_part_of_a_tall_picture_stays(self):
        """VK-63: `cover` cuts the rows that do not fit; `focus` y 0 keeps the top of the picture, y 1 the bottom."""
        img = Image.new("RGB", (72, 48), BLUE)
        ImageDraw.Draw(img).rectangle((0, 0, 71, 3), fill=RED)
        clip = FakeFootageClip([img] * 10)
        self.assertEqual(shot(layer(clip, focus=(0.5, 0.0)), 1.0).getpixel((80, 0)), RED)
        self.assertEqual(shot(layer(clip, focus=(0.5, 1.0)), 1.0).getpixel((80, 0)), BLUE)

    def test_push_zooms_in_over_the_span(self):
        """VK-63: with a push the picture grows by that much each second, so a detail near the edge leaves the frame."""
        img = Image.new("RGB", (72, 48), BLUE)
        ImageDraw.Draw(img).rectangle((0, 0, 3, 47), fill=RED)
        clip = FakeFootageClip([img] * 20)
        self.assertEqual(shot(layer(clip, span=(0.0, 2.0), push=0.0), 1.5).getpixel((0, 45)), RED)
        self.assertEqual(shot(layer(clip, span=(0.0, 2.0), push=1.0), 1.5).getpixel((0, 45)), BLUE)


class TestFootageReview(unittest.TestCase):
    def test_the_push_counts_from_the_start_of_the_span(self):
        """VK-63 (independent review, 2026-11-15): with a span that starts at 1 s the picture is unzoomed at 1 s and zoomed `push` a second later, whatever the scene clock says."""
        img = Image.new("RGB", (72, 48), BLUE)
        ImageDraw.Draw(img).rectangle((0, 0, 3, 47), fill=RED)
        clip = FakeFootageClip([img] * 40)
        fl = layer(clip, span=(1.0, 3.0), push=1.0)
        self.assertEqual((shot(fl, 1.0).getpixel((0, 45)), shot(fl, 2.5).getpixel((0, 45))), (RED, BLUE))

    def test_focus_x_picks_the_part_of_a_wide_picture_that_stays(self):
        """VK-63: on a tall frame a wide clip is cut at the sides; `focus` x 0 keeps the left of the picture and x 1 the right."""
        img = Image.new("RGB", (72, 48), BLUE)
        ImageDraw.Draw(img).rectangle((0, 0, 3, 47), fill=RED)
        clip = FakeFootageClip([img] * 10)

        def left_edge(focus):
            canvas = PillowCanvas((90, 160), (0, 0, 0))
            layer(clip, focus=focus).draw(canvas, 1.0, make_ctx())
            return canvas.image.convert("RGB").getpixel((0, 80))
        self.assertEqual((left_edge((0.0, 0.5)), left_edge((1.0, 0.5))), (RED, BLUE))

    def test_every_tenth_of_a_second_gives_its_own_frame_whatever_the_rounding(self):
        """VK-63: times like 1.3 (that are 1.2999999999999998 away from the start in floats) still show frame 3 at 10 frames a second."""
        fl = layer(span=(1.0, 3.0))
        self.assertEqual([fl.index(1.0 + 0.1 * k) for k in range(12)], list(range(12)))


class TestPushCeiling(unittest.TestCase):
    def test_a_push_stops_at_max_zoom(self):
        """VK-04 (owner, 2026-11-15: a long shot kept zooming until the picture was cut off): with `max_zoom` the scale grows to that value and stays; a pull out stops at it too; without it nothing changes."""
        from vidkit.fx import MicroPush
        self.assertEqual([MicroPush(0.1, max_zoom=1.2).scale_at(t) for t in (0.0, 1.0, 2.0, 50.0)], [1.0, 1.1, 1.2, 1.2])
        self.assertEqual(MicroPush(-0.1, max_zoom=0.8).scale_at(50.0), 0.8)
        self.assertEqual(MicroPush(0.1).scale_at(50.0), 6.0)


class TestFootageLook(unittest.TestCase):
    def test_grain_changes_the_picture_the_same_way_every_time(self):
        """VK-63, VK-01: grain moves the pixels off the flat colour, the same bytes come back for the same frame and seed, another frame or seed differs, and no grain leaves it flat."""
        plain, grainy = layer(), layer(grain=0.2, seed=3)
        self.assertEqual(len(colours(shot(plain, 1.0))), 1)
        self.assertGreater(len(colours(shot(grainy, 1.0))), 20)
        self.assertEqual(shot(grainy, 1.0).tobytes(), shot(layer(grain=0.2, seed=3), 1.0).tobytes())
        self.assertNotEqual(shot(grainy, 1.0).tobytes(), shot(grainy, 1.1).tobytes())
        self.assertNotEqual(shot(grainy, 1.0).tobytes(), shot(layer(grain=0.2, seed=4), 1.0).tobytes())

    def test_grain_keeps_the_mean_brightness(self):
        """VK-63: grain adds noise around zero, so the average colour of the picture stays within a few levels."""
        a, b = shot(layer(), 1.0), shot(layer(grain=0.2), 1.0)
        mean = lambda im: sum(im.tobytes()) / (3 * SIZE[0] * SIZE[1])
        self.assertLess(abs(mean(a) - mean(b)), 4.0)

    def test_vignette_darkens_the_corners_and_not_the_middle(self):
        """VK-63: a vignette darkens the edge of the frame and leaves the centre as it is; none leaves the corners as they are."""
        shaded, plain = shot(layer(vignette=0.8), 1.0), shot(layer(), 1.0)
        self.assertEqual(shaded.getpixel((80, 45)), plain.getpixel((80, 45)))
        self.assertLess(sum(shaded.getpixel((0, 0))), sum(plain.getpixel((0, 0))) * 0.5)
        self.assertEqual(plain.getpixel((0, 0)), RED)

    def test_fades_blend_with_what_lies_below(self):
        """VK-63: fading in starts from what is below (a grey canvas) and ends on the picture; fading out does the reverse; the amount is 0 outside the span."""
        fl = layer(span=(1.0, 3.0), fade=(1.0, 1.0))
        self.assertEqual((fl.amount(0.9), fl.amount(1.0), fl.amount(1.5), fl.amount(2.0), fl.amount(2.5), fl.amount(3.0)), (0.0, 0.0, 0.5, 1.0, 0.5, 0.0))
        start, middle, full = shot(fl, 1.0, (100, 100, 100)), shot(fl, 1.5, (100, 100, 100)), shot(fl, 2.0, (100, 100, 100))
        self.assertEqual((start.getpixel((80, 45)), full.getpixel((80, 45))), ((100, 100, 100), BLUE))
        self.assertTrue(all(min(100, r) < m < max(100, r) for m, r in zip(middle.getpixel((80, 45)), GREEN)))


class TestFootageErrors(unittest.TestCase):
    def test_a_wrong_setting_is_refused_with_how_to_fix_it(self):
        """VK-63, VK-42: a speed of 0, an unknown fit, grain outside 0 to 1 or fades longer than the span are VidkitErrors that name the setting."""
        for kw in ({"speed": 0.0}, {"fit": "stretch"}, {"grain": 2.0}, {"vignette": -0.1}, {"focus": (1.5, 0.5)}, {"fade": (0.8, 0.8)}):
            with self.subTest(kw):
                with self.assertRaises(VidkitError) as caught:
                    layer(**kw)
                self.assertIn("fix:", str(caught.exception))


if __name__ == "__main__":
    unittest.main()
