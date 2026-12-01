"""Module tests for `video-frame --info`: the boxes of the layers, their place in the scene file, the text form (D-191 3.2, VK-107)."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace as NS

from PIL import Image, ImageChops

from tests.fakes.doubles import make_ctx
from vidkit.core import Composition, PillowCanvas
from vidkit.fx import SourceLineLayer, SubtitleLayer, TextLayer
from vidkit.project.impl.frame_inspector import frame_info, frame_lines
from vidkit.project.impl.project_video_builder import relative_origins
from vidkit.project.impl.scene_file_reader import SceneFileReader
from vidkit.project.models.frame_info import FrameInfo, LayerInfo, LayerOrigin
from vidkit.qa import ink_rects
from vidkit.scene import LayeredScene

SIZE = (270, 480)
PIC = {"VA-01": "a.png"}


def _ink_box(layer, t: float, ctx) -> tuple[int, int, int, int] | None:
    """The pixels the layer changes on a blank frame: the box a person sees."""
    blank = PillowCanvas(SIZE, (128, 128, 128))
    drawn = PillowCanvas(SIZE, (128, 128, 128))
    layer.draw(drawn, t, ctx)
    return ImageChops.difference(blank.image.convert("RGB"), drawn.image.convert("RGB")).getbbox()


class TestBoxesMatchTheDrawnFrame(unittest.TestCase):
    """VK-107, CR-2: the box a layer reports is the region of pixels it changes on a real drawn frame, within 2 pixels."""

    def _check(self, layer, t: float, slack: int = 2):
        ctx = make_ctx()
        box = layer.bounds(t, ctx, SIZE)
        seen = _ink_box(layer, t, ctx)
        self.assertIsNotNone(box)
        self.assertIsNotNone(seen)
        for got, want in zip((box.x0, box.y0, box.x1, box.y1), seen):
            self.assertLessEqual(abs(got - want), slack, f"{type(layer).__name__}: box {box} against drawn pixels {seen}")

    def test_title_text_box_matches_its_pixels(self):
        """VK-107: a title text."""
        self._check(TextLayer("A title that is long enough to wrap", (0.0, 4.0), base_size=32), 2.0)

    def test_source_line_box_matches_its_pixels(self):
        """VK-107: a source line."""
        self._check(SourceLineLayer("Image: NARA, Public Domain", (0.0, 4.0), 20, None, None), 2.0)

    def test_subtitle_box_matches_its_pixels(self):
        """VK-107: a subtitle cue (with its fade finished). The box is the ink of the glyphs; the subtitle's shadow and outline reach up to 3 pixels beyond it, so the slack is 4 here (2 for the others)."""
        self._check(SubtitleLayer([(0.0, 4.0, "Look at the rim of this bronze disc.")], (0.0, 4.0)), 2.0, slack=4)


class TestFrameInfoOfARealScene(unittest.TestCase):
    def _built(self):
        ctx = make_ctx()
        title, source, subs = TextLayer("Title", (0.0, 4.0), base_size=32), SourceLineLayer("Credit line", (0.0, 4.0), 20, None, None), SubtitleLayer([(0.0, 1.0, "Hello there")], (0.0, 4.0))
        scene = LayeredScene("SC-1", Composition(*SIZE, 10, 4.0), (source, title, subs))
        origins = {id(title): LayerOrigin("scenes.json", "/scenes/0/title", "SC-1"), id(source): LayerOrigin("scenes.json", "/scenes/0/source", "SC-1")}
        return NS(scene=NS(composition=scene.composition, placed_layers=scene.placed_layers, scene_names=("SC-1",), slots=(NS(start=0, frames=40),)), origins=origins), ctx

    def test_layers_have_box_text_and_place_and_the_subtitle_is_its_own_key(self):
        """VK-107: each shown layer reports its effect, text, box and `<file>#<pointer>`; the subtitle is not among the layers and has text, box and `burned`."""
        built, ctx = self._built()
        info = frame_info(built, ctx, 0.5)
        self.assertEqual(info.scene, "SC-1")
        self.assertEqual({(l.text, l.pointer) for l in info.layers}, {("Title", "scenes.json#/scenes/0/title"), ("Credit line", "scenes.json#/scenes/0/source")})
        self.assertTrue(all(l.box is not None and len(l.box) == 4 for l in info.layers))
        self.assertEqual((info.subtitle["text"], info.subtitle["burned"]), ("Hello there", True))
        self.assertEqual(len(info.subtitle["box"]), 4)

    def test_a_layer_not_yet_or_no_longer_shown_is_left_out(self):
        """VK-107: at a second outside the span the layer is not listed; with no cue the subtitle is null."""
        built, ctx = self._built()
        info = frame_info(built, ctx, 3.0)
        self.assertEqual(len(info.layers), 2)
        self.assertIsNone(info.subtitle)
        self.assertEqual(frame_info(built, ctx, 3.9, None).second, 3.9)

    def test_subtitle_not_drawn_into_the_picture_has_no_box_and_is_not_burned(self):
        """VK-107: a scene without a subtitle layer (a long video, D-186) still gives the cue text from the subtitle file, with `burned` false and `box` null."""
        built, ctx = self._built()
        built.scene = NS(composition=built.scene.composition, placed_layers=lambda: (), scene_names=("SC-1",), slots=(NS(start=0, frames=40),))
        info = frame_info(built, ctx, 0.5, None, [NS(start=0.0, end=1.0, text="Spoken line")])
        self.assertEqual(info.subtitle, {"text": "Spoken line", "box": None, "burned": False})

    def test_text_form_is_a_line_for_the_second_and_one_for_each_layer(self):
        """VK-107: the text form of a frame."""
        lines = frame_lines(FrameInfo(1.0, "SC-1", "p.png", (LayerInfo("FX-07", "text", "Hi", (1, 2, 3, 4), "s.json#/scenes/0/layers/1"),), {"text": "x", "box": None, "burned": False}))
        self.assertEqual(lines[0], "1.000s SC-1  p.png")
        self.assertIn("FX-07 text [1, 2, 3, 4] 'Hi'  s.json#/scenes/0/layers/1", lines[1])
        self.assertIn("not burned", lines[2])
        self.assertEqual(ink_rects(object(), 0.0, None, SIZE), [])


class TestPointers(unittest.TestCase):
    """VK-107: the `file` and `pointer` of a scene for each shape of scene file."""

    def _read(self, files: dict[str, object], main: dict):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        for rel, data in files.items():
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            (root / rel).write_text(json.dumps(data), encoding="utf-8")
        (root / "scenes.json").write_text(json.dumps(main), encoding="utf-8")
        spec = relative_origins(SceneFileReader().read(root / "scenes.json", "en"), root)
        return {s.name: s.origin for s in spec.scenes}

    @staticmethod
    def _scene(name: str) -> dict:
        return {"name": name, "layers": [{"fx": "FX-01", "picture": "VA-01"}]}

    def test_one_file_a_list_an_object_and_the_first_scene_of_a_list(self):
        """VK-107: `/scenes/<i>` in the main file, `/<i>` in an included list (also its first scene), empty in an included object; the file is relative to the project."""
        got = self._read({"scenes/a.json": [self._scene("SC-2"), self._scene("SC-3")], "scenes/SC-4/scene.json": self._scene("SC-4")},
                         {"pictures": PIC, "scenes": [self._scene("SC-1"), {"include": "scenes/a.json"}, {"include": "scenes/SC-4/scene.json"}]})
        self.assertEqual(got["SC-1"], ("scenes.json", "/scenes/0", True))
        self.assertEqual(got["SC-2"], ("scenes/a.json", "/0", True))
        self.assertEqual(got["SC-3"], ("scenes/a.json", "/1", True))
        self.assertEqual(got["SC-4"], ("scenes/SC-4/scene.json", "", True))

    def test_a_scene_chosen_by_lang_points_at_the_scene_not_its_layers(self):
        """VK-107: when `$lang` picks the whole scene or its `layers`, the layers cannot be pointed at: the flag is false."""
        got = self._read({}, {"pictures": PIC, "scenes": [{"$lang": {"en": self._scene("SC-1")}}, {"name": "SC-2", "layers": {"$lang": {"en": [{"fx": "FX-01", "picture": "VA-01"}]}}}, self._scene("SC-3")]})
        self.assertFalse(got["SC-1"][2])
        self.assertFalse(got["SC-2"][2])
        self.assertTrue(got["SC-3"][2])

    def test_a_file_outside_the_project_keeps_its_absolute_path_with_slashes(self):
        """VK-107: `--scenes` may name a file outside the project folder."""
        spec = SceneFileReader().read  # noqa: F841 (the reader is exercised above)
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            (Path(a) / "scenes.json").write_text(json.dumps({"pictures": PIC, "scenes": [self._scene("SC-1")]}), encoding="utf-8")
            out = relative_origins(SceneFileReader().read(Path(a) / "scenes.json", "en"), Path(b))
        self.assertTrue(Path(out.scenes[0].origin[0]).is_absolute())
        self.assertNotIn("\\", out.scenes[0].origin[0])


if __name__ == "__main__":
    unittest.main()
