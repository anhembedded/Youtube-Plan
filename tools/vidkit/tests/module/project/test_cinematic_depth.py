import unittest
from dataclasses import replace
from PIL import Image
from tests.fakes.doubles import make_ctx
from tests.module.project.test_comic_factories import scope
from vidkit.core import Picture, PillowCanvas, VidkitError
from vidkit.project.impl.cinematic_factory import CinematicFullbleedFactory


class TestCinematicDepthFactory(unittest.TestCase):
    def test_depth_renders_through_factory(self):
        size = (64, 64)
        master = Picture(Image.new("RGB", size, (10, 20, 30)), (0, 0, 0))
        background = Picture(Image.new("RGBA", size, (200, 0, 0, 255)), (0, 0, 0))
        subject = Picture(Image.new("RGBA", size, (0, 200, 0, 128)), (0, 0, 0))
        settings = {"fx": "cinematic-fullbleed", "picture": "master", "grade": "none", "grain": 0,
                    "vignette": 0, "letterbox_ratio": 0,
                    "depth_stack": [{"picture": "bg"}, {"picture": "subject"}]}
        layer = CinematicFullbleedFactory().make(settings, replace(scope(), pictures={"master": master, "bg": background, "subject": subject}))
        canvas = PillowCanvas((64, 64))
        layer.draw(canvas, 0, make_ctx())
        self.assertEqual(canvas.image.getpixel((32, 32))[:3], (100, 100, 0))

    def test_invalid_depth_is_rejected(self):
        settings = {"fx": "cinematic-fullbleed", "picture": "VA-01", "depth_stack": [{"picture": "VA-01"}]}
        with self.assertRaises(VidkitError):
            CinematicFullbleedFactory().make(settings, scope())

    def test_depth_blur_and_background_guard(self):
        size = (64, 64)
        master = Picture(Image.new("RGBA", size, (10, 20, 30, 255)), (0, 0, 0))
        transparent = Picture(Image.new("RGBA", size, (0, 200, 0, 100)), (0, 0, 0))
        sc = replace(scope(), pictures={"master": master, "fg": transparent})
        item = {"fx": "cinematic-fullbleed", "picture": "master",
                "depth_stack": [{"picture": "master", "blur_px": 2}, {"picture": "fg", "blur_px": 3}]}
        layer = CinematicFullbleedFactory().make(item, sc)
        self.assertEqual(layer.master_id, "master")
        self.assertEqual(layer._depth[1][0].image.getpixel((32, 32))[3], 100)
        item["depth_stack"][0]["opacity"] = 0.5
        with self.assertRaises(VidkitError):
            CinematicFullbleedFactory().make(item, sc)

    def test_particle_options_through_factory(self):
        settings = {"fx": "cinematic-fullbleed", "picture": "VA-01",
                    "foreground": "red-glow",
                    "particle_options": {"count": 80, "radius_px": [5, 20],
                                         "blur_px": 2, "strength": 0.8, "seed": 4}}
        layer = CinematicFullbleedFactory().make(settings, scope())
        tile = layer._foreground_layer((320, 180), 0)
        self.assertGreater(tile.getchannel("R").getextrema()[1], 0)
        settings["particle_options"]["strength"] = 3
        with self.assertRaises(VidkitError):
            CinematicFullbleedFactory().make(settings, scope())
