"""VK-178: the BP-08 rules stay quiet on the two EP-06 timelines and catch the six defects EP-06 first met (D-234)."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

from vidkit.project import JsonNichePackLoader, RegisterOriginResolver, StandardTimelineViewBuilder
from vidkit.project.impl.scene_key_catalogue import SceneKeyCatalogue
from vidkit.project.impl.timeline_lint_rules import timeline_rules
from vidkit.qa import RuleSetTimelineRules
from vidkit.timeline import GraphEditResolver, JsonEditParser

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "ep06"
REPO = Path(__file__).resolve().parents[4]
SHORT, LONG = (1080, 1920), (1920, 1080)


def lint(data: dict, frame=SHORT, sources: dict | None = None, **pack_lint):
    """The findings of the AMN-13 BP-08 rules on timeline `data`; every clip with a sound or a voice file lasts 2 s (the real files are not in the repository copy)."""
    pack = JsonNichePackLoader(REPO).load("AMN-13")
    spec = JsonEditParser().parse(data, "timeline.json", SceneKeyCatalogue())
    placed = GraphEditResolver().resolve(spec, {c.id: 2.0 for c in spec.clips() if c.audio or c.sound})
    view = StandardTimelineViewBuilder().build(spec, placed, {}, frame, "timeline.json", RegisterOriginResolver(sources or {}))
    return RuleSetTimelineRules(timeline_rules(pack.lint)).run(view), view


def footage(cid: str, start: float, end: float, plate: str, **extra) -> dict:
    return {"id": cid, "start": start, "end": end, "layer": {"fx": "footage-clip", "clip": plate, "fit": "contain"}, **extra}


def still(cid: str, start: float, end: float, plate: str, **extra) -> dict:
    return {"id": cid, "start": start, "end": end, "layer": {"fx": "micro-push", "picture": plate, "dz": 0.0}, **extra}


def build(video: list, overlay: list | None = None, bgm: list | None = None, plates=("PL-1", "PL-2", "PL-3", "PL-4", "PL-5", "PL-6", "PL-7")) -> dict:
    tracks = [{"name": "Pictures", "kind": "video", "clips": video}]
    if overlay:
        tracks.append({"name": "Overlay", "kind": "overlay", "clips": overlay})
    if bgm:
        tracks.append({"name": "Score", "kind": "bgm", "clips": bgm})
    return {"schema": "timeline/1", "clips": {p: f"plates/{p}.mp4" for p in plates}, "pictures": {"PL-9": {"file": "plates/PL-9.png"}}, "tracks": tracks}


class TestEp06StaysClean(unittest.TestCase):
    """VK-178: the two EP-06 timelines give no BP-08 finding."""

    def check(self, name: str, frame):
        data = json.loads((FIXTURES / f"{name}.timeline.json").read_text(encoding="utf-8"))
        sources = json.loads((FIXTURES / f"{name}.sources.json").read_text(encoding="utf-8"))
        found, view = lint(data, frame, sources)
        self.assertEqual([(f.code, f.message) for f in found], [])
        return view

    def test_vk178_short_ep06_gives_no_warning(self):
        """VK-178: VP-041_en (EP-06 Short): `0` BP-08 findings, with every kind of clip read (not a clean result of an empty view)."""
        view = self.check("VP-041_en", SHORT)
        self.assertEqual((len(view.pictures), len(view.overlays), len(view.beds)), (11, 13, 3))
        self.assertTrue(any(s.origin and s.origin.startswith("VF-") for s in view.pictures))

    def test_vk178_long_ep06_gives_no_warning(self):
        """VK-178: VP-042_en (EP-06 Long): `0` BP-08 findings."""
        view = self.check("VP-042_en", LONG)
        self.assertEqual((len(view.pictures), len(view.beds)), (43, 11))


class TestSixDefects(unittest.TestCase):
    """VK-178: the six defects EP-06 first met (D-234, 2026-12-16), each caught."""

    def codes(self, data: dict, **kw) -> list[str]:
        return [f.code for f in lint(data, **kw)[0]]

    def test_regression_vk178_one_photo_held_for_17_seconds(self):
        """VK-178, D-234 (2026-12-16), EP-06 VD-13: S07 to S09 kept one `VA` photo for 17 s of a Short."""
        data = build([still("S07", 0, 6, "PL-1"), still("S08", 6, 12, "PL-1"), still("S09", 12, 17, "PL-1"), footage("S10", 17, 20, "PL-2")])
        self.assertEqual(self.codes(data, sources={"PL-1": "VA-12 photo"}), ["LINT-DWELL"])

    def test_regression_vk178_a_photo_cut_twice(self):
        """VK-178, D-234 (2026-12-16), EP-06 MO-13: a photo cut by the `cover` fit and again by a deep zoom lost the whole scene."""
        clip = {"id": "S04", "duration": 4.0, "picture": "PL-9", "frame": {"zoom": 1.1}, "move": {"zoom": 1.3}}
        data = build([clip])
        pack = JsonNichePackLoader(REPO).load("AMN-13")
        spec = JsonEditParser().parse(data, "timeline.json", SceneKeyCatalogue())
        placed = GraphEditResolver().resolve(spec, {})
        view = StandardTimelineViewBuilder().build(spec, placed, {"PL-9": (2000, 1000)}, SHORT, "timeline.json", RegisterOriginResolver({}))
        self.assertEqual([f.code for f in RuleSetTimelineRules(timeline_rules(pack.lint)).run(view)], ["LINT-DOUBLE-CROP"])

    def test_regression_vk178_a_label_that_drifts_with_the_camera(self):
        """VK-178, D-234 (2026-12-16), EP-06 VD-14: a header badge was drawn into a zooming picture and moved with it."""
        over = [{"id": "hdr", "start": 0.0, "end": 3.0, "layer": {"fx": "micro-push", "picture": "PL-9", "dz": 0.03, "transparent": True}}]
        self.assertEqual(self.codes(build([footage("A", 0, 3, "PL-1")], overlay=over)), ["LINT-TEXT-MOTION"])

    def test_regression_vk178_every_picture_zooms_in(self):
        """VK-178, D-234 (2026-12-16), EP-06 VD-15: nearly every picture clip of the Short pushed in."""
        clips = [{"id": f"P{k}", "duration": 2.0, "picture": "PL-9", "frame": {"zoom": 1.0}, "move": {"zoom": 1.04}} for k in range(6)]
        self.assertEqual(self.codes(build(clips)), ["LINT-CAMERA-MIX"])

    def test_regression_vk178_one_transition_for_every_join(self):
        """VK-178, D-234 (2026-12-16), EP-06: every join of the video was the same crossfade."""
        fade = {"fx": "crossfade", "seconds": 0.35}
        clips = [footage("A", 0, 2, "PL-1")] + [footage(c, 2 * k, 2 * k + 2, f"PL-{k + 1}", transition=fade) for k, c in zip(range(1, 4), "BCD")]
        self.assertEqual(self.codes(build(clips)), ["LINT-JOIN-MIX"])

    def test_regression_vk178_music_too_quiet_under_the_voice(self):
        """VK-178, D-234 (2026-12-16), EP-06: the bed sat 15.5 dB under the voice, below the 8 to 15 dB the channel keeps."""
        bgm = [{"id": "bgm-1", "sound": "BGM-24", "start": 0.0, "end": 4.0, "below_voice_db": 15.5}]
        self.assertEqual(self.codes(build([footage("A", 0, 4, "PL-1")], bgm=bgm)), ["LINT-BED-DB"])


if __name__ == "__main__":
    unittest.main()
