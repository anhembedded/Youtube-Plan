"""Regression tests for the defects the independent review of EPIC-036 C..K found (2026-12-02): each one cites its finding."""
import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

from tests.fakes.doubles import make_ctx
from vidkit.core import PillowCanvas, PillowCanvasFactory, Span, VidkitError
from vidkit.fx import AnchoredShapeLayer, ShapeAnchor, BendField, EffectLayer, Glow, HighlightMark, StaticTrim, TrimRange, Vignette, WarpLayer
from vidkit.core import Rect
from vidkit.project.impl.footage_remap import remapper_of
from vidkit.scene import AdjustSpec, AdjustmentLayer, Layer, LayerKind

from tests.integration.project._vk_project_fixture import write_project
from tests.integration.project.test_vk128_parenting_integration import _frame, _scenes


class _Flat(Layer):
    kind, source, text, span = LayerKind.IMAGE, "", "", Span(0.0, 2.0)

    def __init__(self, colour, box=None):
        self._c, self._box = colour, box

    def draw(self, canvas, t, ctx):
        img = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        ImageDraw.Draw(img).rectangle(self._box or (0, 0, canvas.size[0], canvas.size[1]), fill=self._c)
        canvas.composite(img)


class _Flat1(ShapeAnchor):
    def to_screen(self, camera, t, box, frame_size):
        return Rect(*box)


class TestRegressionEpic036Review(unittest.TestCase):
    def test_regression_freeze_zero_is_a_freeze(self):
        """Incident of 2026-12-02, review B1 (EPIC-036I): `freeze: 0` and `reverse: 0` were dropped because 0 == False; a freeze at the first frame must be built."""
        self.assertIsNotNone(remapper_of({"freeze": 0.0}, 4.0, 1.0, "SC-1"))
        self.assertIsNone(remapper_of({"reverse": False}, 4.0, 1.0, "SC-1"))

    def test_regression_untrimmed_anchored_shape_matches_the_old_ellipse(self):
        """Incident of 2026-12-02, review B2 (EPIC-036F): a shape with no trim must draw the original 4 px ellipse, pixel for pixel."""
        layer = AnchoredShapeLayer(None, (100, 80, 300, 220), Span(0.0, 2.0), shape="circle", anchor=_Flat1())
        canvas = PillowCanvas((400, 300), (0, 0, 0))
        layer.draw(canvas, 1.0, make_ctx())
        expect = Image.new("RGBA", (400, 300), (0, 0, 0, 0))
        ImageDraw.Draw(expect).ellipse([100, 80, 300, 220], outline=(230, 190, 90, 235), width=4)
        ref = PillowCanvas((400, 300), (0, 0, 0))
        ref.composite(expect)
        self.assertIsNone(ImageChops.difference(canvas.image.convert("RGB"), ref.image.convert("RGB")).getbbox())
        half = PillowCanvas((400, 300), (0, 0, 0))
        AnchoredShapeLayer(None, (100, 80, 300, 220), Span(0.0, 2.0), anchor=_Flat1(), schedule=StaticTrim(TrimRange(0.0, 0.5))).draw(half, 1.0, make_ctx())
        self.assertIsNotNone(ImageChops.difference(half.image.convert("RGB"), ref.image.convert("RGB")).getbbox())

    def test_regression_adjust_changes_only_what_is_below_and_only_inside_its_span(self):
        """Incident of 2026-12-02, review B3 (EPIC-036D): a card drawn above the adjust layer keeps its colour; the picture below changes only while the adjust layer is in its span."""
        ctx = make_ctx()
        stack = lambda: [_Flat((200, 100, 50, 255)), AdjustmentLayer(Span(0.0, 1.0), AdjustSpec(brightness=0.5)), _Flat((10, 240, 10, 255), (0, 0, 4, 4))]
        def render(t):
            canvas = PillowCanvas((8, 8), (0, 0, 0))
            for layer in stack():
                if layer.span[0] <= t < layer.span[1]:
                    layer.draw(canvas, t, ctx)
            return canvas.image.convert("RGB")
        inside, outside = render(0.5), render(1.5)
        self.assertEqual(inside.getpixel((6, 6)), (100, 50, 25))      # picture below: darkened inside the span
        self.assertEqual(inside.getpixel((1, 1)), (10, 240, 10))      # card above: untouched
        self.assertEqual(outside.getpixel((6, 6)), (200, 100, 50))    # outside the span: not darkened (the adjust layer is not drawn)

    def test_regression_marks_that_cannot_be_trimmed_say_so_and_bad_numbers_name_the_scene(self):
        """Incident of 2026-12-02, review N1 and N2: `trim` on a ring mark is refused; bad numbers in warp, effect, particles and parent_offset end as a VidkitError with a fix, never a raw Python error."""
        with self.assertRaises(VidkitError) as cm:
            HighlightMark((0, 0, 1, 1), kind="ring", trim=(0.0, 0.5))
        self.assertIn("underline or box", cm.exception.fix)
        cases = [{"fx": "warp", "pins": [{"at": [0.5]}]}, {"fx": "effect", "effects": [{"name": "glow", "radius": "x"}]}, {"fx": "particles", "preset": "snow", "region": [0, 0]},
                 {"fx": "FX-01", "picture": "VA-01", "id": "a", "parent": "b", "parent_offset": 5}, {"fx": "adjust", "brightness": -1}, {"fx": "effect", "effects": ["vignette"], "strength": 3}]
        for layer in cases:
            with self.subTest(layer), tempfile.TemporaryDirectory() as tmp:
                code, env = _frame(write_project(Path(tmp) / "VP-999_r", _scenes([{"fx": "FX-01", "id": "b", "picture": "VA-01"}, layer])), 0.5)
                self.assertNotEqual(code, 0)
                self.assertTrue(env["error"]["fix"], json.dumps(env["error"]))

    def test_regression_light_effects_keep_their_measured_look(self):
        """Incident of 2026-12-02, review N4 (VK-132): the mean brightness of each effect on a fixed picture stays within 1.5 levels of the value measured on 2026-12-02; a looser value needs the owner."""
        img = Image.linear_gradient("L").rotate(90).resize((128, 128)).convert("RGB")
        from vidkit.fx import ChromaticOffset, FilmGrain, LightSweep
        expected = {"glow": (Glow(8.0, 0.5, 100), None), "grain": (FilmGrain(0.08, 3), None), "vignette": (Vignette(0.4), None), "sweep": (LightSweep(0.3, 0.5), None), "chroma": (ChromaticOffset(3.0), None)}
        means = {k: round(sum(e.apply(img, 0.4, 0.5).convert("L").getdata()) / (128 * 128), 1) for k, (e, _) in expected.items()}
        measured = json.loads((Path(__file__).parent / "golden" / "epic036_effect_means.json").read_text(encoding="utf-8"))
        for key, value in means.items():
            self.assertAlmostEqual(value, measured[key], delta=1.5, msg=key)

    def test_regression_a_wrapped_small_layer_keeps_what_lies_under_it(self):
        """Incident of 2026-12-02, found while building EPIC-036O (VK-140): a layer smaller than the frame, wrapped by an animation, a mask or depth, used to blank everything under it to black."""
        from vidkit.fx import DepthLayer
        from vidkit.scene import AnimatedLayer, KeyframeLayerMotion
        ctx = make_ctx()
        for wrap in (lambda l: AnimatedLayer(l, KeyframeLayerMotion(((0.0, 0.0, 0.0, 1.0, 1.0, 0.0),))), lambda l: DepthLayer(l, 0.0, 0.0, 0.0, 0.0)):
            canvas = PillowCanvasFactory().create((40, 40), (0, 0, 255))
            wrap(_Flat((255, 0, 0, 255), (0, 0, 9, 9))).draw(canvas, 0.5, ctx)
            self.assertEqual(canvas.image.getpixel((30, 30)), (0, 0, 255, 255))
            self.assertEqual(canvas.image.getpixel((3, 3)), (255, 0, 0, 255))

    def test_regression_scaled_animation_draws_a_real_frame(self):
        """Incident of 2026-12-02, independent review of EPIC-036 C..P: `AnimatedLayer` with scale other than 1 read `canvas.width`, which `PillowCanvas` lacks, so `react` (default `scale`) and `keys` with scale crashed on the first drawn frame; the old tests only asked for `--info`."""
        from vidkit.scene import AnimatedLayer, KeyframeLayerMotion
        ctx = make_ctx()
        canvas = PillowCanvasFactory().create((40, 40), (0, 0, 255))
        motion = KeyframeLayerMotion(((0.0, 0.0, 0.0, 1.5, 1.0, 0.0),))
        AnimatedLayer(_Flat((255, 0, 0, 255), (0, 0, 40, 40)), motion).draw(canvas, 0.5, ctx)
        self.assertEqual(canvas.image.getpixel((20, 20)), (255, 0, 0, 255))

    def test_regression_a_layer_that_reads_below_rejects_wrapper_keys(self):
        """Incident of 2026-12-02, independent review of EPIC-036 C..P: `adjust` with `enter`, `keys` or `depth` was drawn on a clear canvas, read nothing and turned the picture black with no error; now the read stops with a fix."""
        import tempfile
        from pathlib import Path
        from vidkit.core import VidkitError
        from vidkit.project.impl.intent_wiring import wrap_layer_ai_first
        from vidkit.project.models.scene_model import BaseLayerSpec
        spec = BaseLayerSpec(fx="adjust", extra={"enter": "fade"})
        with self.assertRaises(VidkitError) as cm:
            wrap_layer_ai_first(_Flat((1, 2, 3, 255), (0, 0, 9, 9)), spec, None, None, "SC-1/layers/1")
        self.assertIn("enter", str(cm.exception))
        self.assertTrue(cm.exception.fix)

    def test_regression_a_shorter_png_export_leaves_no_old_frames(self):
        """Incident of 2026-12-02, independent review of EPIC-036 C..P (VK-140): exporting a scene again after shortening it left the old `00061.png`... beside the new frames, so the sequence had the wrong length."""
        import tempfile
        from pathlib import Path
        from vidkit.core import Composition
        from vidkit.media.impl.alpha_encoders import PngSequenceEncoder
        with tempfile.TemporaryDirectory() as tmp:
            out, comp = Path(tmp) / "seq", Composition(2, 2, 10, 1.0)
            frame = bytes(2 * 2 * 4)
            PngSequenceEncoder().encode(iter([frame] * 5), comp, None, out)
            PngSequenceEncoder().encode(iter([frame] * 2), comp, None, out)
            self.assertEqual(len(list(out.glob("*.png"))), 2)

    def test_regression_a_scaled_small_layer_grows_about_its_own_centre(self):
        """Incident of 2026-12-02, D-200 section 2.2: `AnimatedLayer` scaled and turned the whole frame about the frame centre, so a label at a corner drifted to the edge and cost 60 ms a frame; it now grows about its own centre."""
        from vidkit.core import Rect
        from vidkit.scene import AnimatedLayer, KeyframeLayerMotion

        class Corner(_Flat):
            def bounds(self, t, ctx, size):
                return Rect(0, 0, 20, 20)
        canvas = PillowCanvasFactory().create((200, 200), (0, 0, 0))
        AnimatedLayer(Corner((255, 0, 0, 255), (0, 0, 20, 20)), KeyframeLayerMotion(((0.0, 0.0, 0.0, 2.0, 1.0, 0.0),))).draw(canvas, 0.5, make_ctx())
        box = canvas.image.convert("RGB").getbbox()
        self.assertTrue(26 <= box[2] <= 34, box)      # centred on (10,10), 40 px wide: spans -10..30 and is cut at 0 (about the frame centre it would be off the frame)

    def test_regression_lint_rules_see_layers_inside_a_group(self):
        """Review of 2026-12-02, D-200 B1: `items()` stopped at a `GroupLayer`, so lint rules never read the layers inside it."""
        from vidkit.core import Composition, Span
        from vidkit.qa.impl.timeline import items
        from vidkit.scene import GroupLayer, LayeredScene
        inner = _Flat((255, 0, 0, 255), (0, 0, 9, 9))
        scene = LayeredScene("SC-1", Composition(40, 40, 10, 2.0), (GroupLayer(Span(0.0, 2.0), [inner]),))
        self.assertIn(inner, [i.layer for i in items(scene)])

    def test_regression_an_animated_layer_keeps_ink_past_its_bounds(self):
        """Review of 2026-12-02, D-200 B2: the tile cut at `bounds` removed ink a layer draws outside its box (a timeline dimming the frame)."""
        from vidkit.core import Rect
        from vidkit.scene import AnimatedLayer, KeyframeLayerMotion

        class Dimmer(_Flat):
            def bounds(self, t, ctx, size):
                return Rect(80, 80, 120, 120)
        layer = Dimmer((0, 0, 0, 160))
        canvas = PillowCanvasFactory().create((200, 200), (200, 200, 200))
        AnimatedLayer(layer, KeyframeLayerMotion(((0.0, 0.0, 0.0, 1.0, 1.0, 0.0),))).draw(canvas, 0.5, make_ctx())
        self.assertLess(canvas.image.getpixel((5, 5))[0], 150)


if __name__ == "__main__":
    unittest.main()
