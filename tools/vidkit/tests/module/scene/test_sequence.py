import unittest

from tests.fakes.doubles import FlatLayer, make_ctx
from vidkit.core import Composition, PillowFrameBlender, SmoothStep
from vidkit.scene import Crossfade, DissolveLayer, FnLayer, Join, LayeredScene, SceneError, SequentialScene, Slot

FPS, SIZE = 10, (4, 4)


def scene(name, frames, layer=None):
    return LayeredScene(name, Composition(*SIZE, FPS, frames / FPS), (layer or FlatLayer(),))


def sequence(lengths, joins, layers=None, easing=SmoothStep()):
    scenes = [scene(f"S{k}", n, layers[k] if layers else None) for k, n in enumerate(lengths)]
    slots, start = [], 0
    for n in lengths:
        slots.append(Slot(start, n))
        start += n
    return SequentialScene("SEQ", Composition(*SIZE, FPS, start / FPS), scenes, slots, joins, easing)


def grey(frame):
    return frame.getpixel((0, 0))[0]


class TestSequence(unittest.TestCase):
    def test_sequence_frame_equals_the_scene_frame_at_its_local_index(self):
        """VK-10: global frame 7 of a sequence [5, 5] is local frame 2 of the second scene (grey encodes local time 0.2 s = 20)."""
        seq = sequence([5, 5], [Join(0)])
        self.assertEqual(grey(seq.frame(0.7, make_ctx())), 20)
        self.assertEqual(grey(seq.frame(0.2, make_ctx())), 20)

    def test_hard_cut_join_shows_scene_b_from_its_first_frame(self):
        """VK-10: with Join(0) frame 4 is scene A's last frame (local 0.4 s) and frame 5 is scene B's first (local 0)."""
        seq = sequence([5, 5], [Join(0)])
        self.assertEqual((grey(seq.frame(0.4, make_ctx())), grey(seq.frame(0.5, make_ctx()))), (40, 0))

    def test_sequence_rounds_off_grid_time_to_the_nearest_frame(self):
        """VK-10: t = 0.58 s is frame 6 (rounded up, not cut down to 5: local 0.1 s, grey 10); t beyond the end holds the last frame."""
        seq = sequence([5, 5], [Join(0)])
        self.assertEqual((grey(seq.frame(0.52, make_ctx())), grey(seq.frame(0.58, make_ctx()))), (0, 10))
        self.assertEqual(grey(seq.frame(99.0, make_ctx())), grey(seq.frame(0.9, make_ctx())))

    def test_sequence_is_pure_in_any_call_order(self):
        """VK-01: frames asked backwards, twice and alone equal each other."""
        seq = sequence([5, 5], [Join(2, Crossfade(PillowFrameBlender()))])
        ts = [i / FPS for i in range(10)]
        forward = [seq.frame(t, make_ctx()).tobytes() for t in ts]
        backward = [seq.frame(t, make_ctx()).tobytes() for t in reversed(ts)][::-1]
        self.assertEqual(forward, backward)

    def test_join_overlap_blends_with_clamped_eased_u(self):
        """VK-10, VK-11: a 2-frame join between a black and a white scene: frame 5 is A at u = 0 (hold), frame 6 is the mix at u = ease(0.5), frame 7 is B."""
        black, white = FlatLayer((0, 0, 0)), FlatLayer((200, 200, 200))
        seq = sequence([5, 5], [Join(2, Crossfade(PillowFrameBlender()))], [black, white])
        values = [grey(seq.frame(i / FPS, make_ctx())) for i in range(10)]
        self.assertEqual(values[4], 0)
        self.assertEqual(values[5], 0)                                     # u = ease(0) = 0
        self.assertEqual(values[6], round(200 * SmoothStep().value(0.5)))  # u = ease(1/2) = 0.5
        self.assertEqual(values[7], 200)

    def test_scene_extends_past_its_slot_by_the_join_frames(self):
        """VK-10: during the overlap scene A keeps its own time (frame 5 is local 0.5 s of A, not a restart)."""
        seq = sequence([5, 5], [Join(2, Crossfade(PillowFrameBlender()))], [FlatLayer(), FlatLayer((255, 0, 0))])
        self.assertEqual(seq.frame(0.5, make_ctx()).getpixel((0, 0))[:3], (50, 50, 50))

    def test_joins_cannot_overlap_three_scenes(self):
        """VK-10: joins before and after one scene that together exceed its slot are refused."""
        fade = Crossfade(PillowFrameBlender())
        with self.assertRaises(SceneError):
            sequence([5, 3, 5], [Join(2, fade), Join(2, fade)])
        sequence([5, 4, 5], [Join(2, fade), Join(2, fade)])

    def test_sequence_rejects_scenes_of_different_size_or_fps_and_bad_slots(self):
        """VK-10: a scene of another size or fps, a gap between slots, a wrong number of joins or a wrong total length is a SceneError."""
        good = scene("A", 5)
        other = LayeredScene("B", Composition(6, 6, FPS, 0.5), ())
        c = Composition(*SIZE, FPS, 1.0)
        for scenes, slots, joins, comp in (([good, other], [Slot(0, 5), Slot(5, 5)], [Join(0)], c), ([good, good], [Slot(0, 5), Slot(6, 4)], [Join(0)], c),
                                           ([good, good], [Slot(0, 5), Slot(5, 5)], [], c), ([good, good], [Slot(0, 5), Slot(5, 5)], [Join(0)], Composition(*SIZE, FPS, 2.0))):
            with self.assertRaises(SceneError):
                SequentialScene("SEQ", comp, scenes, slots, joins, SmoothStep())

    def test_placed_layers_carry_the_offset(self):
        """VK-10, PRB-9, EPIC-016G: layers of the second scene are reported with that scene's start frame, and `seq.layers` derives from `placed_layers()`."""
        seq = sequence([5, 5], [Join(0)])
        self.assertEqual((seq.layers, [p.offset for p in seq.placed_layers()], [p.scene_name for p in seq.placed_layers()]),
                         (tuple(p.layer for p in seq.placed_layers()), [0, 5], ["S0", "S1"]))


class TestDissolve(unittest.TestCase):
    def make(self, start=0.2, duration=0.4):
        return DissolveLayer(FlatLayer((0, 0, 0)), FlatLayer((200, 200, 200)), start, duration, Crossfade(PillowFrameBlender()), SmoothStep())

    def draw(self, layer, t):
        from vidkit.core import PillowCanvas
        canvas = PillowCanvas(SIZE, (9, 9, 9))
        layer.draw(canvas, t, make_ctx())
        return canvas.image.getpixel((0, 0))[0]

    def test_dissolve_u_is_continuous_in_t_and_equal_to_the_old_formula(self):
        """VK-11: u = ease((t - start) / duration), with start off the frame grid; the old crossfade used the same formula."""
        d = self.make(0.23, 0.41)
        for t in (0.23, 0.3, 0.37, 0.5, 0.63):
            self.assertAlmostEqual(d.amount(t), SmoothStep().value((t - 0.23) / 0.41), places=12)
        self.assertEqual(d.amount(0.64), 1.0)

    def test_dissolve_shows_a_before_start_and_b_after_the_end(self):
        """VK-11: before the start only layer A (0), from start + duration only layer B (200); at the middle the mix."""
        d = self.make()
        self.assertEqual((self.draw(d, 0.1), self.draw(d, 0.6), self.draw(d, 0.7)), (0, 200, 200))
        self.assertEqual(self.draw(d, 0.4), round(200 * 0.5))

    def test_dissolve_exposes_its_transition_span(self):
        """VK-11: the layer reports the span of its transition (qa uses it), and its kind is `transition`."""
        d = self.make()
        self.assertEqual((d.kind, [(s.start, s.end) for s in d.transitions]), ("transition", [(0.2, 0.6000000000000001)]))

    def test_dissolve_is_unknown_when_a_child_is_unknown(self):
        """VK-11: known is the `and` of the children, moving the `or`."""
        legacy = FnLayer(lambda t: None, (0.0, 1.0))
        d = DissolveLayer(FlatLayer(), legacy, 0.1, 0.2, Crossfade(PillowFrameBlender()), SmoothStep())
        self.assertFalse(d.known)
        self.assertTrue(self.make().known)

    def test_dissolve_rejects_a_non_positive_duration(self):
        with self.assertRaises(SceneError):
            self.make(0.2, 0.0)


class TestFnLayer(unittest.TestCase):
    def test_fnlayer_is_unknown_and_pastes_the_frame(self):
        """VK-30: a wrapped old function marks itself unknown and its frame lands on the canvas."""
        from PIL import Image
        from vidkit.core import PillowCanvas
        layer = FnLayer(lambda t: Image.new("RGB", SIZE, (7, 8, 9)), (0.0, 1.0))
        canvas = PillowCanvas(SIZE)
        layer.draw(canvas, 0.0, make_ctx())
        self.assertEqual((layer.known, layer.kind, canvas.image.getpixel((1, 1))), (False, "legacy", (7, 8, 9, 255)))

    def test_fnlayer_rejects_a_frame_of_other_size(self):
        """VK-30: a function that returns a frame of another size fails with a ValueError."""
        from PIL import Image
        from vidkit.core import PillowCanvas
        with self.assertRaises(ValueError):
            FnLayer(lambda t: Image.new("RGB", (6, 6)), (0.0, 1.0)).draw(PillowCanvas(SIZE), 0.0, make_ctx())


class TestCrossfade(unittest.TestCase):
    def test_transition_contract_for_crossfade(self):
        """VK-47, VK-11: blend(a, b, 0) is a, blend(a, b, 1) is b, the size is kept, frames of different sizes are refused."""
        from PIL import Image
        a, b = Image.new("RGBA", SIZE, (0, 0, 0, 255)), Image.new("RGBA", SIZE, (200, 100, 0, 255))
        fade = Crossfade(PillowFrameBlender())
        self.assertEqual((fade.blend(a, b, 0).tobytes(), fade.blend(a, b, 1).tobytes()), (a.tobytes(), b.tobytes()))
        self.assertEqual(fade.blend(a, b, 0.5).getpixel((0, 0)), (100, 50, 0, 255))
        with self.assertRaises(ValueError):
            fade.blend(a, Image.new("RGBA", (6, 6)), 0.5)
