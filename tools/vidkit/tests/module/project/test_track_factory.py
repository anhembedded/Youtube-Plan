import unittest

from PIL import Image, ImageDraw

from vidkit.core import CameraBox, CameraKey, FocusCropPlanner, PaddedLanczosSampler, Picture, PillowFrameBlender, PlannedCameraFactory, SmoothStep, VidkitError
from vidkit.fx import TrackAnimation
from vidkit.project.impl.layer_factories import TrackFactory, standard_layer_registry
from vidkit.project.models.video_build import SceneScope


class Moments:
    """A stand-in clock: a number is seconds, a `say` moment is at 4 s."""

    def at(self, scene, moment):
        return 4.0 if isinstance(moment, dict) else float(moment)


def chart() -> Picture:
    """A white chart with a dashed line across it at row 60."""
    img = Image.new("RGBA", (400, 100), (255, 255, 255, 255))
    d = ImageDraw.Draw(img)
    for x in range(10, 390, 20):
        d.line((x, 60, x + 12, 60), fill=(0, 0, 0, 255), width=3)
    return Picture(img, (255, 255, 255))


def scope():
    cameras = PlannedCameraFactory(FocusCropPlanner(0.5, 160), SmoothStep())
    camera = cameras.build([CameraKey(0.0, CameraBox(200, 50, 400))], (400, 100), (90, 160))
    return SceneScope("SC-2", "", 4.0, (90, 160), {"VA-20": chart()}, {"main": camera}, PaddedLanczosSampler(), PillowFrameBlender(), cameras, Moments())


TRACK = {"points": [[20, 54], [380, 54]], "start": 1.0, "until": 3.0}
ENTRY = {"fx": "FX-18", "camera": "main", "picture": "VA-20", "tracks": [TRACK]}


class TestTrackFactory(unittest.TestCase):
    def test_the_keys_of_a_track_reach_the_effect(self):
        """VK-66: `points`, `start`, `until`, `kind`, `colour`, `width`, `head`, `linger` and `tail` of a track become a `Track`; a track with only the three required keys is a red-less
        accent trail with the defaults."""
        full = {**TRACK, "kind": "shot", "colour": [200, 40, 30], "width": 3, "head": 5, "linger": 1.5, "tail": 0.2}
        layer = TrackFactory().make({**ENTRY, "tracks": [full, TRACK]}, scope())
        self.assertIsInstance(layer, TrackAnimation)
        a, b = layer._tracks
        self.assertEqual((a.kind, a.colour, a.width, a.head, a.linger, a.tail, a.start, a.until), ("shot", (200, 40, 30), 3.0, 5.0, 1.5, 0.2, 1.0, 3.0))
        self.assertEqual((b.kind, b.colour, b.width, b.head, b.linger, b.tail), ("trail", None, 5.0, 8.0, 2.0, 0.35))
        self.assertEqual(a.points, ((20.0, 54.0), (380.0, 54.0)))

    def test_a_moment_of_the_voice_may_start_a_track(self):
        """VK-66, VK-56: `start` and `until` accept a `say` moment like every other timing of a scene (here a stand-in clock answers 4 s)."""
        layer = TrackFactory().make({**ENTRY, "tracks": [{**TRACK, "start": {"say": "x"}, "until": 6.0}]}, scope())
        self.assertEqual((layer._tracks[0].start, layer._tracks[0].until), (4.0, 6.0))

    def test_snap_lays_the_points_on_the_printed_line(self):
        """VK-66: with `snap` the points are moved onto the dashed line of the picture; without it they are used as given."""
        snapped = TrackFactory().make({**ENTRY, "tracks": [{**TRACK, "snap": 0.03}]}, scope())._tracks[0].points
        self.assertTrue(all(abs(y - 60) < 2.0 for _, y in snapped[5:-5]))
        self.assertGreater(len(snapped), 20)

    def test_a_missing_key_names_the_scene_and_what_to_add(self):
        """VK-66, VK-42: an entry with no `camera`, no `tracks`, or a track with no `points`, `start` or `until` is an error that names the scene."""
        track_less = {k: v for k, v in ENTRY.items() if k != "tracks"}
        for entry in ({k: v for k, v in ENTRY.items() if k != "camera"}, track_less, {**ENTRY, "tracks": [{"start": 0.0, "until": 1.0}]}, {**ENTRY, "tracks": [{"points": TRACK["points"], "until": 1.0}]}):
            with self.assertRaises(VidkitError) as caught:
                TrackFactory().make(entry, scope())
            self.assertIn("SC-2", str(caught.exception))

    def test_snap_without_a_picture_is_an_error_and_the_effect_is_registered(self):
        """VK-66, VK-14: `snap` needs the `picture` the camera shows; FX-18 is one more entry in the registry, not a change to `core`."""
        with self.assertRaises(VidkitError):
            TrackFactory().make({k: v for k, v in ENTRY.items() if k != "picture"} | {"tracks": [{**TRACK, "snap": 0.01}]}, scope())
        self.assertIn("FX-18", standard_layer_registry().names())


class TestPanBackdrop(unittest.TestCase):
    def test_an_fx02_entry_may_set_the_colour_around_the_picture(self):
        """VK-66: `backdrop` of an FX-02 entry replaces the picture's own corner colour as what lies outside it (a white chart on a dark frame); without it the picture keeps its own."""
        from vidkit.project.impl.layer_factories import PanFactory
        entry = {"fx": "FX-02", "camera": "main", "picture": "VA-20"}
        self.assertEqual(PanFactory().make({**entry, "backdrop": [18, 22, 26]}, scope())._picture.backdrop, (18, 22, 26))
        self.assertEqual(PanFactory().make(entry, scope())._picture.backdrop, (255, 255, 255))


class TestPushUsesTheSampler(unittest.TestCase):
    def test_an_fx01_entry_is_drawn_by_the_sampler_of_the_build(self):
        """VK-04: the factory gives the scene's sampler to the FX-01 layer, so the accelerated sampler of the build draws every picture (it drew none of them before)."""
        from vidkit.project.impl.layer_factories import PushFactory
        sc = scope()
        self.assertIs(PushFactory().make({"fx": "FX-01", "picture": "VA-20"}, sc)._sampler, sc.sampler)
