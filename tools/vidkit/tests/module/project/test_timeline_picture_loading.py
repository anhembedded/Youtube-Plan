"""VK-164, VK-168: timeline metadata and worker transport leave pixel data behind."""
import pickle
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image

from vidkit.assets import ImageStore
from vidkit.audio import SceneSpan
from vidkit.core import Crop, Ctx, CvCubicSampler, PaddedLanczosSampler, PillowCanvasFactory, Theme, VidkitError
from vidkit.project.impl.file_picture import BoundedPictureCache, FilePicture
from vidkit.project.impl.image_picture_sizer import ImagePictureSizer
from vidkit.project.impl.numeric_moment_resolver import NumericMomentResolver
from vidkit.project.impl.scene_file_reader import SceneFileReader
from vidkit.render import FrameSceneRenderer, MonotonicStopwatch, ParallelSceneRenderer
from vidkit.scene import ReflectiveFingerprinter

from .test_vk166_clip_time import builder, project


class TestTimelinePictures(unittest.TestCase):
    def test_crop_size_matches_toned_pixels_without_decoding_during_sizing(self):
        with tempfile.TemporaryDirectory() as tmp:
            proj = project(Path(tmp))
            path = proj.images / "a.png"
            Image.new("RGBA", (17, 29), (25, 50, 75, 255)).save(path)
            tones = {"VA-01": {"mode": "dim", "crop": [0.1, 0.15, 0.6, 0.8]}}
            with patch("PIL.PngImagePlugin.PngImageFile.load", side_effect=AssertionError("pixel decode")):
                sizes = ImagePictureSizer(ImageStore()).sizes({"VA-01": "a.png"}, tones, proj, "t.json")
            self.assertEqual(sizes, {"VA-01": (8, 19)})

    def test_regression_timeline_workers_draw_the_same_pixels_without_preloading(self):
        """VP-905 video incident: startup exhausted RAM before rendering frame zero."""
        with tempfile.TemporaryDirectory() as tmp:
            proj = project(Path(tmp))
            image = Image.new("RGBA", (64, 64), (90, 35, 20, 255))
            image.paste((0, 170, 130, 100), (10, 20, 45, 50))
            image.save(proj.images / "a.png")
            unused = proj.images / "unused.png"
            image.save(unused)
            spec = SceneFileReader().read_data({
                "pictures": {"VA-01": "a.png", "VA-02": "unused.png"},
                "picture_tones": {"VA-01": {"mode": "dim", "crop": [0, 0, 0.8, 1]}},
                "scenes": [{"name": "A", "source": "background", "cameras": {"cam": {
                    "picture": "VA-01", "units": "ratio", "keys": [
                        {"t": 0, "x": 0.35, "y": 0.50, "w": 0.80},
                        {"t": 0.9, "x": 0.65, "y": 0.52, "w": 0.50},
                    ],
                }}, "layers": [{"fx": "FX-02", "picture": "VA-01", "camera": "cam", "backdrop": [12, 34, 56]}]}],
            }, "t.json")
            spans = {"A": SceneSpan("A", 0, 1)}
            args = spec, proj, spans, NumericMomentResolver(spans), []
            with patch("PIL.PngImagePlugin.PngImageFile.load", side_effect=AssertionError("pixel decode")):
                lazy, _ = builder().build_scene(*args, picture_sizes={"VA-01": (51, 64), "VA-02": (64, 64)})
                transferred = pickle.loads(pickle.dumps(lazy))
            eager, _ = builder().build_scene(*args)
            unused.unlink()
            ctx = Ctx(Theme(), None, None, None, PillowCanvasFactory())
            serial = FrameSceneRenderer(MonotonicStopwatch())
            workers = ParallelSceneRenderer(MonotonicStopwatch(), workers=2, chunk=2)
            expected = list(serial.raw_ranges(eager, ctx, [(0, 10)]))
            self.assertNotEqual(expected[0], expected[-1])
            self.assertEqual(expected, list(workers.raw_ranges(transferred, ctx, [(0, 10)])))

    def test_cache_evicts_decoded_pixels_and_worker_starts_empty(self):
        with tempfile.TemporaryDirectory() as tmp:
            proj = project(Path(tmp))
            first_path, second_path = proj.images / "a.png", proj.images / "b.png"
            Image.new("RGBA", (64, 64), (20, 40, 60, 255)).save(second_path)
            cache = BoundedPictureCache(ImageStore(), 64 * 64 * 4)
            first = FilePicture(first_path, (64, 64), cache)
            second = FilePicture(second_path, (64, 64), cache)
            old = first.resolve()
            self.assertIs(first.resolve(), old)
            second.resolve()
            self.assertIsNot(first.resolve(), old)
            worker_copy = pickle.loads(pickle.dumps(first))
            with patch("PIL.PngImagePlugin.PngImageFile.load", side_effect=AssertionError("worker decode")):
                with self.assertRaisesRegex(AssertionError, "worker decode"):
                    worker_copy.resolve()

    def test_oversized_image_is_reused_while_it_is_active(self):
        with tempfile.TemporaryDirectory() as tmp:
            proj = project(Path(tmp))
            ref = FilePicture(proj.images / "a.png", (64, 64), BoundedPictureCache(ImageStore(), 1))
            self.assertIs(ref.resolve(), ref.resolve())

    def test_regression_samplers_reuse_prepared_pixels_after_source_cache_eviction(self):
        """VP-905 review: two overlapping video plates can exceed the decoded-image budget."""
        with tempfile.TemporaryDirectory() as tmp:
            proj = project(Path(tmp))
            first_path, second_path = proj.images / "a.png", proj.images / "b.png"
            Image.new("RGBA", (64, 64), (20, 40, 60, 160)).save(second_path)
            for sampler in (CvCubicSampler(), PaddedLanczosSampler()):
                with self.subTest(sampler=type(sampler).__name__):
                    cache = BoundedPictureCache(ImageStore(), 64 * 64 * 4)
                    refs = [FilePicture(path, (64, 64), cache) for path in (first_path, second_path)]
                    for ref in refs:
                        sampler.sample(ref, Crop(0, 0, 64), (32, 32))
                    crop = Crop(-10, -10, 84)
                    with patch("PIL.PngImagePlugin.PngImageFile.load", side_effect=AssertionError("pixel decode")):
                        rendered = [sampler.sample(ref, crop, (32, 32)).tobytes() for ref in refs]
                    expected = [sampler.sample_uncached(ImageStore().load(path), crop, (32, 32)).tobytes()
                                for path in (first_path, second_path)]
                    self.assertEqual(rendered, expected)

    def test_file_with_a_new_size_is_rejected_before_compositing(self):
        with tempfile.TemporaryDirectory() as tmp:
            proj = project(Path(tmp))
            ref = FilePicture(proj.images / "a.png", (17, 29), BoundedPictureCache(ImageStore(), 2**20))
            with self.assertRaisesRegex(VidkitError, "decoded size differs"):
                ref.resolve()

    def test_cover_that_rounds_to_empty_is_rejected_during_sizing(self):
        with tempfile.TemporaryDirectory() as tmp:
            proj = project(Path(tmp))
            tones = {"VA-01": {"mode": "none", "cover": [[0, 0, 0.001, 0.001]]}}
            with self.assertRaisesRegex(VidkitError, "cover rounds to an empty rectangle"):
                ImagePictureSizer(ImageStore()).sizes({"VA-01": "a.png"}, tones, proj, "t.json")

    def test_source_replacement_cannot_relabel_cached_pixels(self):
        with tempfile.TemporaryDirectory() as tmp:
            proj = project(Path(tmp))
            path = proj.images / "a.png"
            cache = BoundedPictureCache(ImageStore(), 64 * 64 * 4)
            old = FilePicture(path, (64, 64), cache)
            key = ReflectiveFingerprinter().fingerprint(old)
            self.assertEqual(old.image.getpixel((0, 0)), (90, 90, 90, 255))
            replacement = path.with_name("b.png")
            Image.new("RGBA", (64, 64), (20, 40, 60, 255)).save(replacement)
            replacement.replace(path)
            with self.assertRaisesRegex(VidkitError, "picture changed"):
                ReflectiveFingerprinter().fingerprint(old)
            with self.assertRaisesRegex(VidkitError, "picture changed"):
                pickle.loads(pickle.dumps(old)).resolve()
            current = FilePicture(path, (64, 64), cache)
            self.assertNotEqual(ReflectiveFingerprinter().fingerprint(current), key)
            self.assertEqual(current.image.getpixel((0, 0)), (20, 40, 60, 255))
