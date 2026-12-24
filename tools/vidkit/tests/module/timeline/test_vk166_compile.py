"""Module tests: the timeline module through its public API on real files (VK-162, VK-163, VK-164, VK-166, EPIC-041B)."""
import json
import unittest
from pathlib import Path

from tests.fakes.timeline import DEFAULTS, FakeKeyCatalogue, parse, timeline, video
from vidkit.core import Composition, PillowBlender, SmoothStep
from vidkit.scene import Crossfade, Join, LayeredScene, SequentialScene, Slot
from vidkit.timeline import GraphEditResolver, JsonEditParser, RatioFrameFitter, SceneEditCompiler, TimelineError

ROOT = Path(__file__).resolve().parents[3]
EXAMPLE = ROOT / "docs/schema/examples/timeline.pilot01-excerpt.json"
PILOT = ROOT.parents[1] / "Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/timeline.json"
FRAME = (1920, 1080)


def compile_data(data, sizes=None, lengths=None, frame=FRAME, keys=None):
    spec = JsonEditParser().parse(data, "t.json", keys or FakeKeyCatalogue())
    placed = GraphEditResolver().resolve(spec, lengths or {})
    sizes = sizes if sizes is not None else {p.id: (3000, 1688) for p in spec.pictures}
    return spec, placed, SceneEditCompiler(RatioFrameFitter()).compile(spec, placed, sizes, frame, DEFAULTS)


class TestVk166Compile(unittest.TestCase):
    def test_vk166_compile_matches_expected_scenes(self):
        """VK-166: one scene per `video` clip, named SC-<id>, the camera in ratio units, the join into each scene, spans and seconds."""
        data = timeline([video("A", picture="P", duration=2.0, frame={"box": [0.0, 0.0, 0.5, 0.5]}, move={"zoom": 2.0}, source="museum"),
                         video("B", picture="P", duration=3.0, transition="quick"), video("C", layer={"fx": "FX-22", "name": "x"}, duration=1.0)])
        data["pictures"] = {"P": {"file": "p.jpg"}}
        _, _, out = compile_data(data, sizes={"P": (2000, 1000)}, frame=(1000, 500))
        a, b, c = out.scenes
        self.assertEqual((a["name"], b["name"], c["name"]), ("SC-A", "SC-B", "SC-C"))
        self.assertEqual(a["source"], "museum")
        self.assertNotIn("join", a)
        self.assertEqual(b["join"], {"fx": "FX-11", "seconds": 0.25})
        self.assertEqual(c["join"], {"fx": "FX-11", "seconds": 0.5})                    # the pack's join when a clip names none
        cam = a["cameras"]["main"]
        self.assertEqual((cam["units"], cam["ease"], cam["picture"]), ("ratio", "smooth", "P"))
        self.assertEqual([k["t"] for k in cam["keys"]], [0.0, "end"])
        self.assertEqual((cam["keys"][0]["x"], cam["keys"][0]["y"], cam["keys"][0]["w"]), (0.25, 0.25, 0.5))
        self.assertAlmostEqual(cam["keys"][1]["w"], 0.25)                               # zoom 2 on the same box
        self.assertEqual(a["layers"], [{"fx": "FX-02", "picture": "P", "camera": "main"}])
        self.assertEqual(c["layers"], [{"fx": "FX-22", "name": "x"}])
        self.assertEqual(out.spans, (("SC-A", 0.0, 2.0), ("SC-B", 2.0, 5.0), ("SC-C", 5.0, 6.0)))
        self.assertEqual(out.seconds, 6.0)

    def test_vk166_camera_runs_on_through_the_outgoing_transition(self):
        """VK-166: `through` of a camera is the seconds of the transition out of its scene; the last scene has none."""
        data = timeline([video("A", picture="P", duration=2.0), video("B", picture="P", duration=2.0, transition={"fx": "FX-11", "seconds": 0.4}),
                         video("C", picture="P", duration=2.0)])
        data["pictures"] = {"P": {"file": "p.jpg"}}
        _, _, out = compile_data(data)
        self.assertEqual(out.scenes[0]["cameras"]["main"]["through"], 0.4)
        self.assertEqual(out.scenes[1]["cameras"]["main"]["through"], 0.5)
        self.assertNotIn("through", out.scenes[2]["cameras"]["main"])
        self.assertNotIn("span", out.scenes[0]["layers"][0])                            # a background layer has no span

    def test_vk166_overlay_inner_times_are_clip_relative(self):
        """VK-166: an overlay goes into the scene that holds it with its offset and length; its own span is kept in clip seconds."""
        over = ("overlay", [{"id": "O1", "start": 3.0, "end": 4.5, "layer": {"fx": "FX-22", "name": "n"}},
                         {"id": "O2", "start": {"with": "B", "plus": 0.5}, "duration": 1.0, "source": "src", "layer": {"fx": "FX-22", "span": [0.2, "end"]}}])
        _, _, out = compile_data(timeline([video("A", layer={"fx": "FX-22"}, duration=2.0), video("B", layer={"fx": "FX-22"}, duration=3.0)], o=over))
        self.assertEqual(out.times, ((), ((1, 1.0, 1.5), (2, 0.5, 1.0))))
        layers = out.scenes[1]["layers"]
        self.assertEqual(layers[1]["span"], [0.0, 1.5])
        self.assertEqual(layers[2]["span"], [0.2, "end"])
        self.assertEqual(layers[2]["source"], "src")

    def test_vk166_overlay_across_a_cut_is_split_with_its_own_clock(self):
        """VK-166: an overlay over two `video` clips (a title/chapter card) is cut at the cut; each part keeps span_offset/total_seconds so its fade never restarts. TL-06 stays for an overlay over no picture at all."""
        over = ("overlay", [{"id": "O1", "start": 1.5, "end": 2.5, "layer": {"fx": "chapter-typography", "title": "x"}}])
        _, _, out = compile_data(timeline([video("A", layer={"fx": "FX-22"}, duration=2.0), video("B", layer={"fx": "FX-22"}, duration=2.0)], o=over))
        parts = [s["layers"][-1] for s in out.scenes]
        self.assertEqual([p["span"] for p in parts], [[0.0, 0.5], [0.0, 0.5]])
        self.assertEqual([p["span_offset"] for p in parts], [0.0, 0.5])
        self.assertEqual([p["total_seconds"] for p in parts], [1.0, 1.0])
        gap = ("overlay", [{"id": "O2", "start": 2.2, "end": 2.8, "layer": {"fx": "FX-22"}}])
        with self.assertRaises(TimelineError) as ctx:
            compile_data(timeline([video("A", layer={"fx": "FX-22"}, duration=2.0),
                                   video("B", layer={"fx": "FX-22"}, start=3.0, duration=2.0)], o=gap))
        self.assertEqual(ctx.exception.code, "TL-06")

    def test_vk166_voice_sounds_and_lines(self):
        """VK-166: voice, sound effects, beds and subtitle lines come out as plain tuples sorted by second."""
        voice = ("voice", [{"id": "T2", "audio": "b.mp3", "start": {"after": "T1", "plus": 0.5}, "text": "Second.", "gain_db": -1.0},
                           {"id": "T1", "audio": "a.mp3", "start": 0.2, "text": "First."},
                           {"id": "T3", "audio": "c.mp3", "start": {"after": "T2"}, "text": "Hidden.", "subtitle": False}])
        sfx = ("sfx", [{"id": "S1", "sound": "SFX-01", "start": {"with": "T2"}, "gain_db": -3, "fade_out": 0.2}])
        bgm = ("bgm", [{"id": "M1", "sound": "BGM-01", "start": 0, "duration": "end", "below_voice_db": 24, "fade_in": 1, "loop": True}])
        _, _, out = compile_data(timeline([video("V", layer={"fx": "FX-22"}, end={"after": "T3", "plus": 1.0})], v=voice, s=sfx, m=bgm), lengths={"T1": 1.0, "T2": 2.0, "T3": 1.5, "S1": 0.8})
        self.assertEqual(out.voice, (("a.mp3", 0.2, 1.0, 0.0), ("b.mp3", 1.7, 2.0, -1.0), ("c.mp3", 3.7, 1.5, 0.0)))
        self.assertEqual(out.lines, ((0.2, 1.2, "First."), (1.7, 3.7, "Second.")))
        self.assertEqual(out.sounds[1], ("SFX-01", 1.7, 0.8, "sfx", -3.0, 0.0, 0.2, False))
        self.assertEqual(out.sounds[0], ("BGM-01", 0.0, 6.2, "bgm", 24.0, 1.0, 0.0, True))
        self.assertEqual(out.seconds, 6.2)
        self.assertEqual(len(out.table), 6)

    def test_vk166_bed_without_level_uses_the_pack_default(self):
        """VK-166: a bed that writes no `below_voice_db` gets the pack's default, an effect with no gain gets 0."""
        bgm = ("bgm", [{"id": "M1", "sound": "BGM-01", "start": 0, "duration": "end"}])
        _, _, out = compile_data(timeline([video("V", layer={"fx": "FX-22"}, duration=3.0)], m=bgm))
        self.assertEqual(out.sounds[0][4], DEFAULTS.bed_default_db)

    def test_vk166_transition_errors(self):
        """VK-166, TL-13, TL-14: a transition on the first clip, an unknown pack name, a curve that ratio cameras do not have."""
        with self.assertRaises(TimelineError) as ctx:
            compile_data(timeline([video("A", layer={"fx": "FX-22"}, duration=1.0, transition="quick")]))
        self.assertEqual(ctx.exception.code, "TL-13")
        with self.assertRaises(TimelineError) as ctx:
            compile_data(timeline([video("A", layer={"fx": "FX-22"}, duration=1.0), video("B", layer={"fx": "FX-22"}, duration=1.0, transition="spin")]))
        self.assertEqual(ctx.exception.code, "TL-13")
        spec = parse(timeline([video("A", layer={"fx": "FX-22"}, duration=1.0)]))
        placed = GraphEditResolver().resolve(spec, {})
        bad = type(DEFAULTS)(DEFAULTS.join_fx, 0.5, (), "curve", DEFAULTS.bed_below_db, DEFAULTS.bed_default_db)
        with self.assertRaises(TimelineError) as ctx:
            SceneEditCompiler(RatioFrameFitter()).compile(spec, placed, {}, FRAME, bad)
        self.assertEqual(ctx.exception.code, "TL-14")

    def test_vk166_per_scene_join_matches_rendered_slots(self):
        """VK-166: the spans and the joins of the compiled edit build a real SequentialScene whose slots are the spans in whole frames."""
        data = timeline([video("A", layer={"fx": "FX-22"}, duration=2.0), video("B", layer={"fx": "FX-22"}, duration=1.5, transition={"fx": "FX-11", "seconds": 0.4}),
                         video("C", layer={"fx": "FX-22"}, duration=2.0)])
        _, _, out = compile_data(data)
        fps = 25
        total = Composition(8, 8, fps, out.seconds)
        scenes = [LayeredScene(s["name"], Composition(8, 8, fps, end - start + 1.0), ()) for s, (_, start, end) in zip(out.scenes, out.spans)]
        slots = [Slot(round(start * fps), round((end - start) * fps)) for _, start, end in out.spans]
        joins = [Join(round(s["join"]["seconds"] * fps), Crossfade(PillowBlender())) for s in out.scenes[1:]]
        seq = SequentialScene("S", total, scenes, slots, joins, SmoothStep())
        self.assertEqual([(s.start, s.frames) for s in seq.slots], [(0, 50), (50, 38), (88, 50)])
        self.assertEqual([j.frames for j in seq.joins], [10, 12])


class TestVk162RealFiles(unittest.TestCase):
    def test_vk162_example_and_pilot_draft_parse_resolve_and_compile(self):
        """VK-162, VK-163, VK-166: the schema example and the Pilot 01 draft read, resolve with measured lengths and compile."""
        for path in (EXAMPLE, PILOT):
            data = json.loads(path.read_text(encoding="utf-8"))
            spec = JsonEditParser().parse(data, path.name, FakeKeyCatalogue())
            lengths = {c.id: 3.0 for c in spec.clips() if c.kind in ("voice", "sfx")}
            placed = GraphEditResolver().resolve(spec, lengths)
            sizes = {p.id: (3000, 1688) for p in spec.pictures}
            out = SceneEditCompiler(RatioFrameFitter()).compile(spec, placed, sizes, FRAME, DEFAULTS)
            self.assertEqual(len(out.scenes), len([c for t in spec.tracks if t.kind == "video" for c in t.clips]), path.name)
            self.assertAlmostEqual(out.spans[-1][2], out.seconds)
            self.assertAlmostEqual(out.spans[0][1], 0.0)

    def test_vk162_schema_and_reader_have_the_same_keys(self):
        """VK-162: every key the schema allows is a key the reader reads, and the other way round."""
        from vidkit.timeline import CLIP_KEYS, FILE_KEYS, FRAME_KEYS, PICTURE_KEYS, REF_KEYS, TRACK_KEYS, TRANSITION_KEYS
        schema = json.loads((ROOT / "docs/schema/timeline.schema.json").read_text(encoding="utf-8"))
        defs = schema["$defs"]
        self.assertEqual(set(schema["properties"]), set(FILE_KEYS))
        self.assertEqual(set(defs["track"]["properties"]), set(TRACK_KEYS))
        self.assertEqual(set(defs["frame"]["properties"]), set(FRAME_KEYS))
        self.assertEqual(set(defs["ref"]["properties"]), set(REF_KEYS))
        self.assertEqual(set(schema["properties"]["pictures"]["additionalProperties"]["properties"]), set(PICTURE_KEYS))
        self.assertEqual(set(defs["videoClip"]["properties"]["transition"]["oneOf"][1]["properties"]), set(TRANSITION_KEYS))
        for kind, keys in CLIP_KEYS:
            body = defs[f"{kind}Clip"]
            allowed = set(defs["clip"]["properties"]) | set(body.get("properties", {}))
            self.assertEqual(allowed, set(keys), kind)
