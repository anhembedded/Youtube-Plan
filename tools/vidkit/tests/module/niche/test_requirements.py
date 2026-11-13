import unittest

from tests.fakes.doubles import make_picture
from vidkit.core import CameraBox, Composition, FocusCropPlanner, PaddedLanczosSampler, PlannedCameraFactory, SmoothStep, VidkitError
from vidkit.niche import (ArchivePhotoRequest, ArchivePhotoUseCase, ComparisonRequest, ComparisonUseCase, MapJourneyRequest, MapJourneyUseCase, SingleObjectRequest, SingleObjectUseCase,
                          TimelineRequest, TimelineUseCase)

COMP = Composition(136, 240, 10, 3.0)
PIC = make_picture()


class TestRequestsAreChecked(unittest.TestCase):
    def builders(self, source: str):
        sampler = PaddedLanczosSampler()
        cameras = PlannedCameraFactory(FocusCropPlanner(0.5, 240), SmoothStep())
        return {
            "single object": lambda: SingleObjectUseCase().build(SingleObjectRequest(PIC, "Short sword", source, COMP)),
            "comparison": lambda: ComparisonUseCase(sampler).build(ComparisonRequest(PIC, PIC, (100, 120, 300, 180), (150, 100, 250, 220), source, COMP)),
            "map journey": lambda: MapJourneyUseCase(sampler, cameras).build(MapJourneyRequest(PIC, CameraBox(0, 0, 400), ((100, 100), (300, 200)), source, COMP)),
            "archive photo": lambda: ArchivePhotoUseCase().build(ArchivePhotoRequest(PIC, "Still in use", source, COMP)),
            "timeline": lambda: TimelineUseCase().build(TimelineRequest(PIC, (("5th c. BCE", "this sword"), ("19th c.", "still in use")), None, source, COMP)),
        }

    def test_every_use_case_refuses_an_empty_source_line_and_names_what_to_give(self):
        """VK-16 (independent review of groups V and W, 2026-11-13: the single object case built a scene with no source line): a picture without a source cannot be credited, so
        each of the five use cases raises a VidkitError that says what to give when the source is empty or only spaces, and builds when it is given."""
        for source in ("", "   "):
            for name, build in self.builders(source).items():
                with self.subTest(name, source=source), self.assertRaises(VidkitError) as cm:
                    build()
                self.assertIn("source", str(cm.exception))
                self.assertIn("fix:", str(cm.exception))
        for name, build in self.builders("The Met").items():
            with self.subTest(name):
                self.assertEqual(build().composition, COMP)


if __name__ == "__main__":
    unittest.main()
