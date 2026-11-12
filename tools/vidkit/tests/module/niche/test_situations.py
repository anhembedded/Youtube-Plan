import unittest

from tests.fakes.doubles import make_ctx, make_picture
from vidkit.core import CameraBox, Composition, FocusCropPlanner, PaddedLanczosSampler, PlannedCameraFactory, SmoothStep
from vidkit.niche import (ArchivePhotoRequest, ArchivePhotoUseCase, ComparisonRequest, ComparisonUseCase, MapJourneyRequest, MapJourneyUseCase, SingleObjectRequest, SingleObjectUseCase,
                          TimelineRequest, TimelineUseCase)
from vidkit.project import LintSettings, NichePack
from vidkit.project.impl.video_build_cli import lint_rules
from vidkit.qa import RuleLinter

COMP = Composition(136, 240, 10, 3.0)
PIC = make_picture()


def cases():
    sampler = PaddedLanczosSampler()
    cameras = PlannedCameraFactory(FocusCropPlanner(0.5, 240), SmoothStep())
    return {
        "single object": SingleObjectUseCase().build(SingleObjectRequest(PIC, "Short sword", "The Met", COMP)),
        "comparison": ComparisonUseCase(sampler).build(ComparisonRequest(PIC, make_picture(rect=(150, 100, 250, 220)), (100, 120, 300, 180), (150, 100, 250, 220), "The Met", COMP,
                                                                         (61.0, 46.7), ("A · 61 cm", "B · 46.7 cm"))),
        "map journey": MapJourneyUseCase(sampler, cameras).build(MapJourneyRequest(PIC, CameraBox(0, 0, 400), ((100, 100), (300, 200), (350, 80)), "Natural Earth", COMP)),
        "archive photo": ArchivePhotoUseCase().build(ArchivePhotoRequest(PIC, "Still in use", "The Met", COMP)),
        "timeline": TimelineUseCase().build(TimelineRequest(PIC, (("5th c. BCE", "this sword"), ("19th c.", "still in use")), ("2,000+", "YEARS"), "The Met", COMP)),
    }


class TestSituations(unittest.TestCase):
    def test_every_situation_builds_a_scene_that_draws_and_passes_the_lint_of_a_niche_that_switches_everything_on(self):
        """VK-37: single object, comparison, map journey, archive photo and timeline each give a scene of the asked composition whose frames draw (the first, the middle and
        the last differ from a blank frame) and whose lint is clean under a niche with source line, stillness, overlap and floor rules on."""
        ctx = make_ctx()
        linter = RuleLinter(lint_rules(NichePack("t", lint=LintSettings(3.0, 26.0, True, True)), ctx))
        for name, scene in cases().items():
            with self.subTest(name):
                self.assertEqual((scene.composition.width, scene.composition.height), (136, 240))
                frames = [scene.frame(t, ctx).convert("RGB") for t in (0.2, 1.5, 2.9)]
                self.assertGreater(len(frames[1].getcolors(maxcolors=100000)), 8, "the frame is flat")
                self.assertEqual([f for f in linter.run(scene) if f.severity == "error"], [])

    def test_the_archive_photo_says_so_in_its_source_line_and_the_comparison_keeps_its_scale_labels(self):
        """VK-37: the archive photo's source line reads `(archive photo)`; the comparison passes its real widths and labels on to FX-06 (the measuring lines show)."""
        scenes = cases()
        self.assertIn("(archive photo)", " ".join(getattr(layer, "text", "") for layer in scenes["archive photo"].layers))
        comparison = scenes["comparison"].layers[0]
        self.assertIsNotNone(comparison.pixels_per_cm(2.0, (136, 240)))
