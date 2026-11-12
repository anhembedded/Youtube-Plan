import unittest

from vidkit.core import CameraBox, CameraKey, FocusCropPlanner, PaddedLanczosSampler, PlannedCameraFactory, SmoothStep
from tests.module.core.test_sampler import picture


class TestCameraFrame(unittest.TestCase):
    def test_box_larger_than_image_keeps_whole_image_in_frame(self):
        """VK-06: a camera box larger than the picture shows the whole picture; the sides are backdrop, never an edge of the picture cut off."""
        pic = picture(300, 200)
        planner = FocusCropPlanner(0.5, 100)
        cam = PlannedCameraFactory(planner, SmoothStep()).build([CameraKey(0.0, CameraBox(150, 100, 900))], pic.image.size, (100, 100))
        frame = PaddedLanczosSampler().sample(pic, cam.crop_at(0.0), (100, 100))
        self.assertEqual(frame.getpixel((0, 0)), (143, 140, 142, 255))
        self.assertTrue(any(frame.getpixel((x, y))[0] > 200 for x in range(100) for y in range(100)))
