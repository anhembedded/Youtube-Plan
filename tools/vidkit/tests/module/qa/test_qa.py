import unittest
from pathlib import Path

from tests.fakes.doubles import FACTS_OK, FixedProbe, make_picture
from vidkit.core import Composition, MediaFacts
from vidkit.fx import ImageLayer, SourceLineLayer
from vidkit.qa import ProbeFactsChecker, RuleLinter, SourceLineRule
from vidkit.scene import LayeredScene

COMP = Composition(1080, 1920, 30, 2.0)


def lint(layers):
    return RuleLinter((SourceLineRule(),)).run(LayeredScene("SC-1", COMP, tuple(layers)))


class TestLint(unittest.TestCase):
    def test_lint_flags_image_without_matching_source_line(self):
        """VK-16, VK-42: missing line, different text, short span and empty source are all reported with scene and second."""
        pic = make_picture()
        ok = lint([ImageLayer(pic, (0.0, 2.0), "S"), SourceLineLayer("S", (0.0, 2.0))])
        self.assertEqual(ok, [])
        for layers in ([ImageLayer(pic, (0.0, 2.0), "S")],
                       [ImageLayer(pic, (0.0, 2.0), "S"), SourceLineLayer("Other", (0.0, 2.0))],
                       [ImageLayer(pic, (0.0, 2.0), "S"), SourceLineLayer("S", (0.5, 2.0))],
                       [ImageLayer(pic, (0.0, 2.0), "  "), SourceLineLayer("  ", (0.0, 2.0))]):
            found = lint(layers)
            self.assertEqual(len(found), 1)
            self.assertEqual((found[0].scene, found[0].second), ("SC-1", 0.0))


class TestFacts(unittest.TestCase):
    def test_file_facts_check_flags_wrong_size_fps_duration(self):
        """VK-03: a file that does not match its composition is reported."""
        self.assertEqual(ProbeFactsChecker(FixedProbe(FACTS_OK)).check(Path("a.mp4"), COMP), [])
        bad = MediaFacts(720, 1280, 25.0, 3.0, 1, 0)
        codes = {f.code for f in ProbeFactsChecker(FixedProbe(bad)).check(Path("a.mp4"), COMP)}
        self.assertEqual(codes, {"FACT-SIZE", "FACT-FPS", "FACT-DURATION", "FACT-STREAMS"})
        self.assertTrue(all(f.file == "a.mp4" for f in ProbeFactsChecker(FixedProbe(bad)).check(Path("a.mp4"), COMP)), "the file must be named")

    def test_no_audio_expected_when_the_clip_has_none(self):
        silent = MediaFacts(1080, 1920, 30.0, 2.0, 1, 0)
        self.assertEqual(ProbeFactsChecker(FixedProbe(silent), expect_audio=False).check(Path("a.mp4"), COMP), [])
        self.assertEqual({f.code for f in ProbeFactsChecker(FixedProbe(silent)).check(Path("a.mp4"), COMP)}, {"FACT-STREAMS"})

    def test_one_frame_of_duration_tolerance(self):
        near = MediaFacts(1080, 1920, 30.0, 2.03, 1, 1)
        self.assertEqual(ProbeFactsChecker(FixedProbe(near)).check(Path("a.mp4"), COMP), [])
