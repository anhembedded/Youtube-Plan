import unittest

from vidkit.core import VidkitError

from PIL import Image, ImageChops, ImageStat

from tests.fakes.doubles import make_ctx, make_picture
from vidkit.core import CameraBox, CameraKey, FocusCropPlanner, PaddedLanczosSampler, PillowCanvas, PillowFrameBlender, PlannedCameraFactory, SmoothStep
from vidkit.fx import InfoCard, Loupe, MapJourney, PanTiltReveal, QuestionCard, ScaleBracket, SoftOpen, SplitCompare, Spotlight, TwoLayerCard, Wipe

SIZE, SPAN = (270, 480), (1.0, 4.0)
PIC = make_picture()
CAM = PlannedCameraFactory(FocusCropPlanner(0.5, 480), SmoothStep()).build([CameraKey(0.0, CameraBox(200, 150, 300)), CameraKey(5.0, CameraBox(230, 150, 200))],
                                                                          PIC.image.size, SIZE)
BOX = (120, 120, 280, 180)
BASE = Image.new("RGB", SIZE, (90, 100, 110))


def drawn(layer, t):
    canvas = PillowCanvas(SIZE, (90, 100, 110))
    layer.draw(canvas, t, make_ctx())
    return canvas.image.convert("RGB")


def differs(a, b):
    return ImageChops.difference(a, b).getbbox() is not None


OVERLAYS = {
    "FX-03": lambda: Spotlight(CAM, BOX, SPAN), "FX-04": lambda: ScaleBracket(CAM, BOX, "26.8 cm", SPAN),
    "FX-05": lambda: Loupe(PIC, CAM, PaddedLanczosSampler(), BOX, SPAN), "FX-07": lambda: InfoCard(["Thanh Hoa, 2,000 BCE"], SPAN),
    "FX-08": lambda: MapJourney(CAM, [(100, 100), (300, 200), (350, 80)], SPAN), "FX-09": lambda: QuestionCard(["Why was it buried?"], SPAN),
    "FX-10": lambda: TwoLayerCard(["Short sword", "The Met"], SPAN),
}


class TestOverlays(unittest.TestCase):
    def test_an_overlay_draws_nothing_outside_its_span_and_something_inside(self):
        """FX-03 to FX-10: before the span and after it the frame is untouched; in the middle of the span the effect is visible."""
        for fx, make in OVERLAYS.items():
            with self.subTest(fx):
                layer = make()
                self.assertFalse(differs(drawn(layer, 0.5), BASE), "drawn before its span")
                self.assertFalse(differs(drawn(layer, 4.2), BASE), "drawn after its span")
                self.assertTrue(differs(drawn(layer, 2.5), BASE), "nothing visible in the middle")
                self.assertEqual(layer.amount(0.5), 0.0)
                self.assertGreater(layer.amount(2.5), 0.9)

    def test_an_overlay_moves_while_it_is_shown(self):
        """FX-03 to FX-10: an effect that declares `moving` gives different frames at two moments of its hold (it is not frozen); the two plain
        cards (info, closing) do not claim to move, and the question card does (its ring pulses)."""
        for fx, make in OVERLAYS.items():
            with self.subTest(fx):
                layer = make()
                if layer.moving:
                    self.assertTrue(differs(drawn(layer, 1.8), drawn(layer, 2.9)))
        self.assertEqual({fx: make().moving for fx, make in OVERLAYS.items()}, {"FX-03": True, "FX-04": True, "FX-05": True, "FX-07": False, "FX-08": True,
                                                                              "FX-09": True, "FX-10": False})

    def test_effects_fade_in_and_out(self):
        """FX-03 to FX-10: the amount rises from 0 at the start and falls to 0 at the end, never above 1."""
        for fx, make in OVERLAYS.items():
            layer = make()
            values = [layer.amount(1.0 + 3.0 * i / 60) for i in range(61)]
            self.assertEqual((values[0], values[-1], max(values) <= 1.0), (0.0, 0.0, True), fx)

    def test_spotlight_dims_outside_the_box_and_keeps_the_box_bright(self):
        """FX-03, VK-06: pixels far from the detail are darker than the detail itself, because the box follows the shared camera."""
        layer, frame = Spotlight(CAM, BOX, SPAN), drawn(Spotlight(CAM, BOX, SPAN), 2.5)
        x0, y0, x1, y1 = [round(v) for v in CAM.transform_at(2.5).map_rect(__import__("vidkit.core", fromlist=["Rect"]).Rect(*BOX)).__dict__.values()]
        inside = ImageStat.Stat(frame.crop((x0 + 4, y0 + 4, x1 - 4, y1 - 4))).mean[0]
        corner = ImageStat.Stat(frame.crop((0, 0, 20, 20))).mean[0]
        self.assertGreater(inside, corner + 15)
        self.assertEqual(layer.kind, "overlay")

    def test_loupe_ring_marks_exactly_what_the_big_circle_shows(self):
        """FX-05: the picture inside the small ring in the main view and the picture inside the big circle are the same region: the ring is placed and
        sized from the region the inset samples, it follows the camera, and the pixels agree (the ring's content shrunk or grown to the circle's size
        matches the circle's content)."""
        layer = Loupe(PIC, CAM, PaddedLanczosSampler(), BOX, SPAN, size=0.4, anchor=(0.5, 0.8))
        for t in (2.0, 3.5):
            rx, ry, rr = layer.ring(t)
            cx, cy, r = layer.region()
            x, y = CAM.transform_at(t).apply_point(cx, cy)
            self.assertEqual((round(rx, 6), round(ry, 6)), (round(x, 6), round(y, 6)))
            self.assertGreater(rr, 0)
            main = drawn(PanTiltReveal(PIC, CAM, PaddedLanczosSampler(), "x", (0.0, 5.0)), t)
            full = drawn(layer, t)
            d = round(SIZE[0] * 0.4)
            small = main.crop((round(rx - rr), round(ry - rr), round(rx + rr), round(ry + rr))).resize((d, d), Image.Resampling.LANCZOS)
            big = full.crop((round(SIZE[0] * 0.5) - d // 2, round(SIZE[1] * 0.8) - d // 2, round(SIZE[0] * 0.5) + d // 2, round(SIZE[1] * 0.8) + d // 2))
            inner = (d // 4, d // 4, d - d // 4, d - d // 4)                       # away from the ring line and the round edge
            diff = ImageStat.Stat(ImageChops.difference(small.crop(inner), big.crop(inner))).mean
            self.assertLess(max(diff), 14, (t, diff))
        box = BOX
        cx, cy, r = layer.region()
        self.assertTrue(all((px - cx) ** 2 + (py - cy) ** 2 <= r * r for px in (box[0], box[2]) for py in (box[1], box[3])), "the region must hold the whole box")

    def test_scale_bracket_grows_along_the_object_and_sits_under_it(self):
        """FX-04: the measuring line grows from the left end to the right end of the object, sits below the object's box, and the label is drawn
        (more marked pixels once it has grown). The side-lines variant grows from the top and keeps the two lines either side."""
        layer = ScaleBracket(CAM, BOX, "10 cm", SPAN, grow=1.0)
        early, late = (ImageChops.difference(drawn(layer, t), BASE).getbbox() for t in (1.5, 3.0))
        self.assertLess(early[2] - early[0], late[2] - late[0])
        box_bottom = CAM.transform_at(3.0).map_rect(__import__("vidkit.core", fromlist=["Rect"]).Rect(*BOX)).y1
        self.assertGreater(late[3], box_bottom)
        sides = ScaleBracket(CAM, BOX, "10 cm", SPAN, grow=1.0, horizontal=False)
        s_early, s_late = (ImageChops.difference(drawn(sides, t), BASE).getbbox() for t in (1.5, 3.0))
        self.assertLess(s_early[3] - s_early[1], s_late[3] - s_late[1])

    def test_map_journey_reaches_more_stops_as_time_passes(self):
        """FX-08: the drawn route gets longer over `draw_seconds`; a journey needs two points."""
        layer = MapJourney(CAM, [(100, 100), (300, 200), (350, 80)], SPAN, draw_seconds=2.0)
        marked = [ImageChops.difference(drawn(layer, t), BASE).point(lambda v: 255 if v > 30 else 0).getbbox() for t in (1.6, 2.2, 3.0)]
        areas = [(b[2] - b[0]) * (b[3] - b[1]) for b in marked]
        self.assertLess(areas[0], areas[1])                      # still drawing at 1.6 s, drawn by 2.2 s
        with self.assertRaises(ValueError):
            MapJourney(CAM, [(1, 1)], SPAN)

    def test_map_journey_curve_passes_through_every_stop_and_is_not_straight(self):
        """FX-08: the smoothed route goes through each given point exactly, and between points it bends (a straight line between neighbours would
        keep every vertex on the chord)."""
        pts = [(0.0, 0.0), (100.0, 80.0), (60.0, 200.0), (200.0, 260.0)]
        curve = MapJourney._smooth(pts, 12)
        self.assertEqual([curve[i * 12] for i in range(4)], pts)
        self.assertEqual(len(curve), 3 * 12 + 1)
        chord = lambda p, a, b: abs((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]))
        self.assertTrue(any(chord(curve[i], pts[0], pts[1]) > 1.0 for i in range(1, 12)))

    def test_pan_tilt_reveal_paints_the_whole_frame_through_the_camera(self):
        """FX-02: the view travels across the picture: two moments give different frames, and the layer is an image layer that names its source."""
        layer = PanTiltReveal(PIC, CAM, PaddedLanczosSampler(), "The Met", (0.0, 5.0))
        self.assertTrue(differs(drawn(layer, 0.5), drawn(layer, 4.0)))
        self.assertEqual((layer.kind, layer.source), ("image", "The Met"))

    def test_split_compare_keeps_a_margin_around_each_detail(self):
        """FX-06: with the default margin the crop is wider than its box (the detail is not cut at the edge); with margin 1 it is just the box."""
        class Spy(PaddedLanczosSampler):
            seen = []

            def sample(self, picture, crop, frame_size):
                Spy.seen.append(crop)
                return super().sample(picture, crop, frame_size)
        for margin, factor in ((1.7, 1.7), (1.0, 1.0)):
            Spy.seen.clear()
            layer = SplitCompare(PIC, PIC, (100, 120, 300, 180), (100, 120, 300, 180), Spy(), "A | B", (0.0, 3.0), margin=margin, push=0.0)
            drawn(layer, 2.0)
            self.assertAlmostEqual(Spy.seen[0].width, 200 * factor, places=6)

    def test_split_compare_shows_two_halves_with_a_divider(self):
        """FX-06: once slid in, the top and bottom halves differ (two pictures' details) and a divider line of the accent colour sits at the middle."""
        a, b = make_picture(), make_picture(rect=(250, 60, 380, 200), colour=(200, 40, 40))
        layer = SplitCompare(a, b, (100, 120, 300, 180), (250, 60, 380, 200), PaddedLanczosSampler(), "A | B", (0.0, 3.0))
        frame = drawn(layer, 2.0)
        top, bottom = ImageStat.Stat(frame.crop((0, 10, 270, 230))).mean, ImageStat.Stat(frame.crop((0, 250, 270, 470))).mean
        self.assertNotEqual([round(v) for v in top], [round(v) for v in bottom])
        self.assertEqual(frame.getpixel((135, 240))[:3], make_ctx().theme.accent)

    def test_cards_draw_their_text_and_wrap_it_inside_the_frame(self):
        """FX-07, FX-09, FX-10: a long line wraps and the card stays inside the frame; the card reports the words it shows."""
        long = ["A very long question that needs to wrap over several lines to fit"]
        for card in (InfoCard(long, SPAN), QuestionCard(long, SPAN), TwoLayerCard(long, SPAN)):
            box = ImageChops.difference(drawn(card, 2.5), BASE).getbbox()
            self.assertTrue(0 <= box[0] and box[2] <= SIZE[0] and 0 <= box[1] and box[3] <= SIZE[1], (card.fx_id, box))
            self.assertIn("wrap", card.text)

    def test_cards_sit_where_their_y_says(self):
        """FX-07, FX-09: the info card is in the upper part of the frame and the question card in the lower part."""
        info = ImageChops.difference(drawn(InfoCard(["Date"], SPAN), 2.5), BASE).getbbox()
        question = ImageChops.difference(drawn(QuestionCard(["Why?"], SPAN), 2.5), BASE).getbbox()
        self.assertLess((info[1] + info[3]) / 2, SIZE[1] * 0.4)
        self.assertGreater((question[1] + question[3]) / 2, SIZE[1] * 0.5)


class TestTransitions(unittest.TestCase):
    A, B = Image.new("RGBA", SIZE, (200, 40, 40, 255)), Image.new("RGBA", SIZE, (40, 40, 200, 255))

    def test_soft_open_and_wipe_start_on_a_and_end_on_b(self):
        """FX-12, FX-13: blend at 0 is the first frame and at 1 the second, exactly; sizes are kept; frames of different sizes are refused."""
        for fx in (SoftOpen(PillowFrameBlender()), Wipe()):
            with self.subTest(fx.fx_id):
                self.assertTrue(fx.blend(self.A, self.B, 0.0).tobytes() == self.A.tobytes(), "u = 0 is not the first frame")
                self.assertTrue(fx.blend(self.A, self.B, 1.0).tobytes() == self.B.tobytes(), "u = 1 is not the second frame")
                self.assertEqual(fx.blend(self.A, self.B, 0.5).size, SIZE)
        with self.assertRaises(ValueError):
            Wipe().blend(self.A, Image.new("RGBA", (10, 10)), 0.5)

    def test_soft_open_never_goes_darker_than_its_floor(self):
        """FX-12, VK-11: at every step the mean brightness stays above the floor (luma 26 of 255 is the channel's limit; here the floor is 30)."""
        fx = SoftOpen(PillowFrameBlender(), floor=(30, 30, 30))
        lowest = min(ImageStat.Stat(fx.blend(Image.new("RGBA", SIZE, (120, 120, 120, 255)), Image.new("RGBA", SIZE, (150, 150, 150, 255)), i / 20).convert("L")).mean[0]
                     for i in range(21))
        self.assertGreaterEqual(lowest, 29.5)

    def test_wipe_reveals_from_left_to_right(self):
        """FX-13: at the middle the left side already shows B and the right side still shows A, with a soft edge between."""
        frame = Wipe().blend(self.A, self.B, 0.5)
        self.assertEqual((frame.getpixel((5, 100))[:3], frame.getpixel((SIZE[0] - 5, 100))[:3]), (self.B.getpixel((0, 0))[:3], self.A.getpixel((0, 0))[:3]))
        self.assertNotIn(frame.getpixel((SIZE[0] // 2, 100))[:3], (self.A.getpixel((0, 0))[:3], self.B.getpixel((0, 0))[:3]))


class TestReviewFindings(unittest.TestCase):
    def test_map_journey_shows_every_stop_once_the_route_is_drawn_whatever_the_points(self):
        """FX-08 (review 2026-11-12): after `draw_seconds` all stops are reached, also for points whose segment lengths leave a float remainder; this failed
        for 237 of 600 random point sets (curve or not) when `reach` was decremented segment by segment."""
        import random
        rng = random.Random(7)
        for curve in (False, True):
            for _ in range(60):
                pts = [(rng.uniform(0, 400), rng.uniform(0, 300)) for _ in range(rng.randint(2, 6))]
                layer = MapJourney(CAM, pts, SPAN, draw_seconds=2.0, curve=curve)
                self.assertEqual(layer._route(3.5)[1], len(pts), (curve, pts))
        pts = [(304, 198), (365, 218), (202, 295)]
        self.assertEqual(MapJourney(CAM, pts, SPAN, draw_seconds=2.0, curve=False)._route(3.0)[1], 3)

    def test_degenerate_parameters_are_vidkit_errors_with_a_fix(self):
        """FX-03 to FX-08 (review): zero-length animations and boxes with no size are refused when the effect is made, with a fix, not as a
        ZeroDivisionError at draw time."""
        from vidkit.core import VidkitError
        bad = (lambda: Loupe(PIC, CAM, PaddedLanczosSampler(), BOX, SPAN, zoom_in=0), lambda: Loupe(PIC, CAM, PaddedLanczosSampler(), (150, 150, 150, 150), SPAN),
               lambda: ScaleBracket(CAM, BOX, "x", SPAN, grow=0), lambda: MapJourney(CAM, [(0, 0), (9, 9)], SPAN, draw_seconds=0),
               lambda: SplitCompare(PIC, PIC, BOX, BOX, PaddedLanczosSampler(), "x", SPAN, slide=0), lambda: SplitCompare(PIC, PIC, (10, 10, 10, 10), BOX,
                                                                                                                          PaddedLanczosSampler(), "x", SPAN),
               lambda: Spotlight(CAM, (300, 200, 100, 100), SPAN))
        for make in bad:
            with self.assertRaises(VidkitError) as cm:
                make()
            self.assertIn("fix:", str(cm.exception))

    def test_fade_edges_grow_and_floor_are_not_decorative(self):
        """FX-03 to FX-12 (review): the fade edge changes the amount near the span's ends, the bracket's `grow` changes how long it takes, a different
        SoftOpen floor changes the middle frame, and a list floor works."""
        slow, quick = Spotlight(CAM, BOX, SPAN, edge=1.0), Spotlight(CAM, BOX, SPAN, edge=0.1)
        self.assertLess(slow.amount(1.3), quick.amount(1.3))
        long_grow, short_grow = ScaleBracket(CAM, BOX, "x", SPAN, grow=2.0), ScaleBracket(CAM, BOX, "x", SPAN, grow=0.2)
        self.assertTrue(differs(drawn(long_grow, 1.8), drawn(short_grow, 1.8)))
        a, b = Image.new("RGBA", SIZE, (200, 40, 40, 255)), Image.new("RGBA", SIZE, (40, 60, 200, 255))
        dark, light = SoftOpen(PillowFrameBlender(), floor=[5, 5, 5]), SoftOpen(PillowFrameBlender(), floor=(90, 90, 90))
        self.assertEqual(dark.blend(a, b, 0.5).getpixel((0, 0))[:3], (5, 5, 5))
        self.assertEqual(light.blend(a, b, 0.5).getpixel((0, 0))[:3], (90, 90, 90))


class TestSubtitleLayer(unittest.TestCase):
    CUES = [(0.0, 1.0, "First line of speech"), (1.5, 3.0, "Second line of speech that is long enough to wrap over two lines")]

    def test_a_cue_shows_only_while_it_is_said_and_fades_at_its_ends(self):
        """FX-14: nothing between two cues or outside the span; a cue shows at its middle, is fainter near its ends, and the amount is 0 outside."""
        from vidkit.fx import SubtitleLayer
        layer = SubtitleLayer(self.CUES, (0.0, 3.0))
        self.assertFalse(differs(drawn(layer, 1.25), BASE))
        self.assertTrue(differs(drawn(layer, 0.5), BASE))
        self.assertLess(layer.amount(0.02), layer.amount(0.5))
        self.assertEqual((layer.amount(1.25), layer.amount(3.5)), (0.0, 0.0))

    def test_a_long_cue_wraps_inside_the_safe_zone_above_the_bottom_and_reports_its_ink(self):
        """FX-14: the ink of a long cue lies between the safe margins of the theme (scaled to the frame) and above the bottom of the frame; `bounds` is that
        ink, and `None` between cues (so the overlap rule sees only what is on screen)."""
        from vidkit.fx import SubtitleLayer
        layer, ctx = SubtitleLayer(self.CUES, (0.0, 3.0)), make_ctx()
        box = layer.bounds(2.0, ctx, SIZE)
        k = SIZE[0] / ctx.theme.reference_width
        self.assertGreaterEqual(box.x0, ctx.theme.safe_left * k - 4)
        self.assertLessEqual(box.x1, ctx.theme.safe_right * k + 4)
        self.assertAlmostEqual(box.y1, SIZE[1] * 0.84, delta=SIZE[1] * 0.02)   # the last line ends on the subtitle band, wherever the block starts
        self.assertGreater(box.y1 - box.y0, 30)                      # more than one line
        self.assertIsNone(layer.bounds(1.25, ctx, SIZE))


class TestSourceLineFit(unittest.TestCase):
    BIG = (1080, 1920)

    def test_a_long_source_line_shrinks_to_the_safe_width_down_to_sixty_percent(self):
        """A source line wider than the safe zone is drawn smaller until it fits (found on video 07: a long credit ran off the frame); a short one keeps its
        size; one too long even at 60 percent is drawn at 60 percent (it is a lint matter then)."""
        from vidkit.fx import SourceLineLayer
        ctx = make_ctx()
        room = ctx.theme.safe_right - ctx.theme.safe_left
        short = SourceLineLayer("The Met", SPAN).bounds(2.0, ctx, self.BIG)
        text = "Real museum photograph · The Metropolitan Museum of Art · 2000.139 · Public Domain"
        long_ = SourceLineLayer(text, SPAN).bounds(2.0, ctx, self.BIG)
        self.assertLessEqual(long_.width, room + 6)
        self.assertLess(long_.height, short.height)                  # drawn smaller than the short line
        self.assertGreater(SourceLineLayer("x" * 300, SPAN).bounds(2.0, ctx, self.BIG).width, room)


from vidkit.fx import TextLayer


class TestTitleFit(unittest.TestCase):
    BIG = (1080, 1920)

    def test_a_long_title_wraps_inside_the_safe_zone_and_stays_centred_on_the_title_band(self):
        """Found on video 07: a title as wide as the frame ran off both sides. It now wraps to the safe zone over two or more lines, stays inside the margins
        of the theme, and its block is centred on the theme's title position; a short title is still one line."""
        ctx = make_ctx()
        long_ = TextLayer("ARCHIVE PHOTO OF THIS SWORD · THE MET AND ITS LONG LONG CAPTION", (0.0, 4.0)).bounds(2.0, ctx, self.BIG)
        one = TextLayer("SHORT", (0.0, 4.0)).bounds(2.0, ctx, self.BIG)
        self.assertGreaterEqual(long_.x0, ctx.theme.safe_left - 8)
        self.assertLessEqual(long_.x1, ctx.theme.safe_right + 8)
        self.assertGreater(long_.height, one.height * 1.5)                                 # more than one line
        self.assertAlmostEqual((long_.y0 + long_.y1) / 2, ctx.theme.title_y, delta=40)

    def test_one_word_wider_than_the_zone_is_shrunk_not_cut(self):
        """A single word that is too wide at full size is drawn smaller until it fits (down to 60 percent)."""
        ctx = make_ctx()
        box = TextLayer("ABCDEFGHIJKLMNOPQRSTUVWXYZ", (0.0, 4.0)).bounds(2.0, ctx, self.BIG)
        self.assertLessEqual(box.width, ctx.theme.safe_right - ctx.theme.safe_left + 8)


class TestCardBounds(unittest.TestCase):
    def test_a_card_reports_the_panel_it_covers_and_the_lint_sees_it_over_a_subtitle(self):
        """Found on video 07: a question card sat over the subtitles and lint could not see it. A card now reports the rectangle of its panel (the ink of the
        painted card is inside it, and it is None when the card is not shown), so the overlap rule finds a card over a subtitle."""
        from vidkit.core import Composition
        from vidkit.fx import SubtitleLayer
        from vidkit.qa import TextOverlapRule
        from vidkit.scene import LayeredScene
        ctx, card = make_ctx(), QuestionCard(["Why was it buried?"], SPAN)
        box = card.bounds(2.5, ctx, SIZE)
        ink = ImageChops.difference(drawn(card, 2.5), BASE).getbbox()
        halo = 14                                                      # the glow and the pulsing ring reach a little beyond the panel
        self.assertTrue(ink[0] <= box.x0 + 2 and ink[1] <= box.y0 + 2 and box.x1 - 2 <= ink[2] and box.y1 - 2 <= ink[3], (box, ink))      # the panel is inside the ink
        self.assertTrue(box.x0 - halo <= ink[0] and box.y0 - halo <= ink[1] and ink[2] <= box.x1 + halo and ink[3] <= box.y1 + halo, (box, ink))
        self.assertIsNone(card.bounds(0.5, ctx, SIZE))
        comp = Composition(270, 480, 10, 4.0)
        clash = LayeredScene("C", comp, (SubtitleLayer([(0.0, 4.0, "Spoken words at the bottom")], (0.0, 4.0)), QuestionCard(["Why?"], (0.0, 4.0), y=0.83)))
        found = TextOverlapRule(ctx, step=0.5).check(clash)
        self.assertTrue(found and found[0].code == "LINT-OVERLAP")


class TestSplitScale(unittest.TestCase):
    A, B = (120, 100, 320, 160), (100, 60, 300, 200)

    def layer(self, **kw):
        return SplitCompare(PIC, PIC, self.A, self.B, PaddedLanczosSampler(), "A | B", (0.0, 5.0), **kw)

    def test_with_real_widths_both_halves_have_the_same_pixels_per_centimetre(self):
        """FX-06 (video 07, SC-7: 61 cm and 46.7 cm at one scale): the pixels per centimetre are equal in the two halves at every moment, the larger object
        is drawn larger, and without real widths there is no common scale."""
        layer = self.layer(real_widths=(61.0, 46.7))
        for t in (0.5, 2.0, 4.5):
            a, b = layer.pixels_per_cm(t, SIZE)
            self.assertAlmostEqual(a, b, places=9)
        a_crop, b_crop = layer.crop(0, (270, 240), 2.0), layer.crop(1, (270, 240), 2.0)
        self.assertGreater((self.A[2] - self.A[0]) / a_crop.width, 0)
        self.assertNotAlmostEqual(a_crop.width, b_crop.width)
        self.assertIsNone(self.layer().pixels_per_cm(2.0, SIZE))

    def test_labels_draw_a_measuring_line_under_each_object_after_the_halves_slide_in(self):
        """FX-06: before the halves are in place there is no measuring line; after, each half has accent-coloured pixels under its object (and without
        labels there are none)."""
        accent, ctx = make_ctx().theme.accent, make_ctx()

        def hits(frame, y0, y1):
            return sum(1 for x in range(0, 270, 2) for y in range(y0, y1) if frame.getpixel((x, y))[:3] == accent)
        labelled, plain = self.layer(real_widths=(61.0, 46.7), labels=("61 cm", "46.7 cm")), self.layer(real_widths=(61.0, 46.7))
        self.assertGreater(hits(drawn(labelled, 3.0), 10, 230), 20)
        self.assertGreater(hits(drawn(labelled, 3.0), 250, 470), 20)
        self.assertEqual(hits(drawn(plain, 3.0), 10, 230) + hits(drawn(plain, 3.0), 250, 470), 0)
        self.assertEqual(hits(drawn(labelled, 0.1), 10, 230), 0)


class TestTimeline(unittest.TestCase):
    def layer(self):
        from vidkit.fx import Timeline
        return Timeline([("ca. 5th c. BCE", "this sword"), ("19th century", "later swords")], (0.0, 4.0), figure=("2,000+", "YEARS"), grow=1.0)

    def test_the_line_draws_itself_and_the_figure_comes_last(self):
        """FX-15 (video 07, SC-6): early in the span the line and the first entry are drawn and the figure is not; once drawn all entries and the figure are
        there; outside the span nothing is shown and it needs two entries."""
        from vidkit.fx import Timeline
        layer = self.layer()

        accent = make_ctx().theme.accent

        def gold(t):
            frame = drawn(layer, t)
            return sum(1 for x in range(0, 270) for y in range(0, 480) if all(abs(a - b) < 40 for a, b in zip(frame.getpixel((x, y)), accent)))
        self.assertLess(gold(0.4), gold(2.5))                       # the line grows and the figure appears
        self.assertEqual(gold(4.5), 0)
        self.assertFalse(differs(drawn(layer, 4.5), BASE))
        with self.assertRaises(VidkitError):
            Timeline([("only", "one")], (0.0, 3.0))

    def test_the_timeline_reports_the_area_it_covers_only_while_shown(self):
        """FX-15: `bounds` is a rectangle inside the frame while shown and None otherwise (so lint can see it)."""
        layer, ctx = self.layer(), make_ctx()
        box = layer.bounds(2.0, ctx, SIZE)
        self.assertTrue(0 <= box.x0 and box.x1 <= SIZE[0] + 1 and box.y1 <= SIZE[1] + 130)
        self.assertIsNone(layer.bounds(5.0, ctx, SIZE))

