import unittest

from vidkit.timeline import EditDefaults, GraphEditResolver, JsonEditParser, RatioFrameFitter, SceneEditCompiler
from vidkit.timeline.contracts.key_catalogue import KeyCatalogue


class _Keys(KeyCatalogue):
    def unknown(self, fx, layer):
        return ()


def compile_timeline(clips, overlays=()):
    data = {"schema": "timeline/1", "pictures": {"P": {"file": "p.png"}},
            "tracks": [{"name": "v", "kind": "video", "clips": clips},
                       {"name": "o", "kind": "overlay", "clips": list(overlays)}]}
    spec = JsonEditParser().parse(data, "t", _Keys())
    defaults = EditDefaults("FX-11", 0.5, (), "smooth", (10.0, 30.0), 22.0)
    return SceneEditCompiler(RatioFrameFitter()).compile(
        spec, GraphEditResolver().resolve(spec, {}), {"P": (2048, 1152)}, (1920, 1080), defaults)


def beat(cid, start, end, transition=None):
    clip = {"id": cid, "start": start, "end": end,
            "layer": {"fx": "cinematic-fullbleed", "picture": "P"}}
    if transition:
        clip["transition"] = transition
    return clip


class TestCinematicJoins(unittest.TestCase):
    def test_dissolve_and_fade_black_words_compile_to_catalogue_joins(self):
        out = compile_timeline([beat("A", 0, 2), beat("B", 2, 4, {"fx": "dissolve", "seconds": 0.35}),
                                beat("C", 4, 6, {"fx": "fade-black", "seconds": 0.7})])
        self.assertNotIn("join", out.scenes[0])
        self.assertEqual(out.scenes[1]["join"], {"fx": "FX-11", "seconds": 0.35})
        self.assertEqual(out.scenes[2]["join"], {"fx": "FX-12", "seconds": 0.7, "floor": [0, 0, 0]})

    def test_cut_compiles_as_zero_overlap(self):
        out = compile_timeline([beat("A", 0, 2), beat("B", 2, 4, "cut")])
        self.assertEqual(out.scenes[1]["join"]["seconds"], 0.0)

    def test_a_chapter_card_across_cuts_is_cut_with_its_own_clock(self):
        overlay = {"id": "CH", "start": 1.0, "end": 5.0,
                   "layer": {"fx": "chapter-typography", "kicker": "CHƯƠNG HAI", "title": "Người chịu nghe"}}
        out = compile_timeline([beat("A", 0, 2), beat("B", 2, 4), beat("C", 4, 6)], [overlay])
        parts = [s["layers"][-1] for s in out.scenes]
        self.assertEqual([p["span"] for p in parts], [[0.0, 1.0], [0.0, 2.0], [0.0, 1.0]])
        self.assertEqual([p["span_offset"] for p in parts], [0.0, 1.0, 3.0])
        self.assertEqual([p["total_seconds"] for p in parts], [4.0, 4.0, 4.0])
        self.assertEqual([t[-1][1] for t in out.times], [1.0, 0.0, 0.0])

    def test_an_overlay_inside_one_beat_keeps_its_written_span(self):
        overlay = {"id": "END", "start": 0.5, "end": 1.5,
                   "layer": {"fx": "comic-panel", "picture": "P", "span": [0.0, 1.0]}}
        out = compile_timeline([beat("A", 0, 2)], [overlay])
        layer = out.scenes[0]["layers"][-1]
        self.assertNotIn("span_offset", layer)
        self.assertEqual(layer["span"], [0.0, 1.0])


if __name__ == "__main__":
    unittest.main()
