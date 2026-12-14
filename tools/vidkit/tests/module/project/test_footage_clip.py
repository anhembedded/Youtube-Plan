import tempfile
import unittest
from pathlib import Path

from tests.fakes.doubles import FakeFootageSource
from tests.module.project.test_layer_keys import Seconds
from tests.module.project.test_video_builder import make_project, scenes_file
from vidkit.core import CameraBox, CameraKey, FocusCropPlanner, PaddedLanczosSampler, PillowFrameBlender, PlannedCameraFactory, SmoothStep, VidkitError
from vidkit.fx import FootageLayer
from vidkit.project.impl.layer_factories import FootageFactory, standard_layer_registry
from tests.fakes.scene_file_builder import SceneFileVideoBuilder as ProjectVideoBuilder
from vidkit.project.impl.transition_factories import standard_transition_registry
from vidkit.project.models.video_build import SceneScope
from vidkit.scene import CumulativeBoundary
from vidkit.assets import ImageStore
from vidkit.audio import MarkdownScriptVoiceReader, SrtReader, WordSceneAligner

FPS = 10


def scope(footage=None, clips=None):
    cameras = PlannedCameraFactory(FocusCropPlanner(0.5, 160), SmoothStep())
    return SceneScope("SC-1", "NARA", 4.0, (90, 160), {}, {}, PaddedLanczosSampler(), PillowFrameBlender(), cameras, Seconds(),
                      {"VA-41": Path("c.mp4")} if clips is None else clips, footage, FPS)


ENTRY = {"fx": "FX-17", "clip": "VA-41", "from": 6.0, "span": [0.0, 2.0]}


class TestFootageFactory(unittest.TestCase):
    def test_the_keys_of_an_entry_reach_the_layer_and_the_clip_is_cut_from_the_second_asked_for(self):
        """VK-63: `clip`, `from`, `span`, `fit`, `focus`, `speed`, `push`, `grain`, `vignette`, `fade` and `seed` reach the layer, and the source is asked for the file, the start second, the
        seconds the span plays (span times speed, plus one frame) and the frame rate of the video."""
        source = FakeFootageSource()
        entry = {**ENTRY, "fit": "contain", "focus": [0.2, 0.3], "speed": 1.5, "push": 0.02, "grain": 0.1, "vignette": 0.3, "fade": 0.5, "seed": 7}
        layer = FootageFactory().make(entry, scope(source))
        self.assertIsInstance(layer, FootageLayer)
        self.assertEqual((layer._fit, layer._focus, layer._speed, layer._push, layer._grain, layer._vignette, layer._fade), ("contain", (0.2, 0.3), 1.5, 0.02, 0.1, 0.3, (0.5, 0.5)))
        from vidkit.core import Span
        self.assertEqual((layer.span, layer.source, layer.fx_id), (Span(0.0, 2.0), "NARA", "FX-17"))
        self.assertEqual(source.calls, [(Path("c.mp4"), 6.0, 2.0 * 1.5 + 1 / FPS, float(FPS))])

    def test_fade_may_be_two_numbers_and_an_entry_without_options_keeps_the_defaults(self):
        """VK-63: `fade` as `[in, out]` sets the two fades; an entry that gives only the clip and the span plays it covering the frame with no grain, vignette, push or fade."""
        layer = FootageFactory().make({**ENTRY, "fade": [0.2, 0.4]}, scope(FakeFootageSource()))
        self.assertEqual(layer._fade, (0.2, 0.4))
        plain = FootageFactory().make(ENTRY, scope(FakeFootageSource()))
        self.assertEqual((plain._fit, plain._speed, plain._push, plain._grain, plain._vignette, plain._fade), ("cover", 1.0, 0.0, 0.0, 0.0, (0.0, 0.0)))

    def test_a_clip_the_scene_file_does_not_list_names_the_scene_and_clips(self):
        """VK-63, VK-42: an entry that names a clip that `clips` does not list, or a build with no footage source, is an error that names the scene and says what to add."""
        for sc in (scope(FakeFootageSource(), clips={}), scope(None)):
            with self.assertRaises(VidkitError) as caught:
                FootageFactory().make(ENTRY, sc)
            self.assertIn("SC-1", str(caught.exception))
            self.assertIn("clips", str(caught.exception))

    def test_a_span_longer_than_the_clip_says_how_long_it_can_be(self):
        """VK-63, VK-42: when the file has less than the span plays from `from`, the error gives the seconds the clip has and the span that fits."""
        with self.assertRaises(VidkitError) as caught:
            FootageFactory().make({**ENTRY, "from": 9.0, "span": [0.0, 3.0]}, scope(FakeFootageSource(length=10.0)))
        text = str(caught.exception)
        self.assertIn("has only 1.00 s", text)
        self.assertIn("shorten the span to 1.00 s", text)

    def test_a_span_that_fits_to_the_frame_is_accepted_and_a_wrong_speed_is_a_factory_error(self):
        """VK-63 (independent review, 2026-11-15): a clip with exactly one frame less than the span plays is accepted; a speed of 0 or a span that ends before it starts is an error of the effect, not of the cutter."""
        FootageFactory().make({**ENTRY, "from": 9.0, "span": [0.0, 1.0]}, scope(FakeFootageSource(length=9.9)))
        for entry in ({**ENTRY, "speed": 0.0}, {**ENTRY, "span": [2.0, 1.0]}):
            with self.assertRaises(VidkitError) as caught:
                FootageFactory().make(entry, scope(FakeFootageSource()))
            self.assertIn("SC-1", str(caught.exception))

    def test_the_effect_is_registered_for_scene_files(self):
        """VK-14, VK-63: FX-17 is one more entry in the registry, not a change to `core`."""
        self.assertIn("FX-17", standard_layer_registry().names())


def builder(footage) -> ProjectVideoBuilder:
    return ProjectVideoBuilder(ImageStore(), SrtReader(), MarkdownScriptVoiceReader(), WordSceneAligner(), standard_layer_registry(), standard_transition_registry(),
                               PaddedLanczosSampler(), PillowFrameBlender(), PlannedCameraFactory(FocusCropPlanner(0.5, 160), SmoothStep()), CumulativeBoundary(), footage=footage)


class TestFootageInTheBuild(unittest.TestCase):
    def data(self, **changes):
        data = scenes_file(clips={"VA-41": "clip.mp4"})
        data["scenes"][0]["layers"] = [{"fx": "FX-17", "clip": "VA-41", "span": [0.0, 3.0], "grain": 0.05}]
        data.update(changes)
        return data

    def test_a_scene_plays_a_clip_listed_in_clips_relative_to_the_images_folder(self):
        """VK-63: `clips` maps a VA ID to a video file under the images folder; an FX-17 entry of a scene becomes a `FootageLayer` of that scene, cut at the frame rate of the project."""
        with tempfile.TemporaryDirectory() as tmp:
            project = make_project(Path(tmp), self.data())
            (project.images / "clip.mp4").write_bytes(b"x")
            source = FakeFootageSource()
            video = builder(source).build(project)
            layers = [p.layer for p in video.scene.placed_layers() if isinstance(p.layer, FootageLayer)]
            self.assertEqual([p.scene_name for p in video.scene.placed_layers() if isinstance(p.layer, FootageLayer)], ["SC-1"])
            self.assertEqual(len(layers), 1)
            self.assertEqual((source.calls[0][0].name, source.calls[0][3]), ("clip.mp4", float(project.fps)))

    def test_a_clip_whose_file_is_missing_names_the_clip(self):
        """VK-63, VK-42: a path in `clips` that is not a file stops the build naming the clip and saying where the path is read from."""
        with tempfile.TemporaryDirectory() as tmp:
            project = make_project(Path(tmp), self.data())
            with self.assertRaises(VidkitError) as caught:
                builder(FakeFootageSource()).build(project)
            self.assertIn("VA-41", str(caught.exception))
            self.assertIn("images folder", str(caught.exception))


if __name__ == "__main__":
    unittest.main()


class TestPictureCredits(unittest.TestCase):
    def test_an_entry_with_its_own_source_shows_that_credit_over_its_own_span(self):
        """VK-16 (owner, 2026-11-15: one credit line for a whole scene named pictures that were not on screen): an entry with `source` becomes an image layer with that source and a source line
        with the same text over the span of the entry; the scene's `source` is not used for it; `backdrop` sets the colour around a picture."""
        with tempfile.TemporaryDirectory() as tmp:
            data = scenes_file()
            data["scenes"][0]["source"] = ""
            data["scenes"][0]["layers"] = [{"fx": "FX-01", "picture": "VA-01", "span": [0.0, 2.0], "source": "Hải quân Mỹ", "backdrop": [1, 2, 3]}]
            video = builder(FakeFootageSource()).build(make_project(Path(tmp), data))
            first = [p.layer for p in video.scene.placed_layers() if p.scene_name == "SC-1"]
            image = next(x for x in first if x.kind == "image")
            lines = [x for x in first if x.kind == "source_line"]
            from vidkit.core import Span
            self.assertEqual((image.source, [(x.text, x.span) for x in lines]), ("Hải quân Mỹ", [("Hải quân Mỹ", Span(0.0, 2.0))]))
            self.assertEqual(image._picture.backdrop, (1, 2, 3))
