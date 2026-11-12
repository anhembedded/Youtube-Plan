import json
import tempfile
import unittest
from pathlib import Path

from vidkit.core import Theme, VidkitError
from vidkit.project import JsonNichePackLoader, MapPolicy, NichePack, PolicyMapChecker
from vidkit.qa import ReviewProfile

ROOT = Path(__file__).resolve().parents[5]


def pack_in(tmp: Path, name: str, data, folder=None) -> Path:
    d = tmp / "Docs" / "Niches" / (folder or name)
    d.mkdir(parents=True, exist_ok=True)
    (d / "pack.json").write_text(data if isinstance(data, str) else json.dumps(data), encoding="utf-8")
    return d / "pack.json"


class TestPackLoader(unittest.TestCase):
    def test_a_pack_lists_only_what_its_niche_decides_and_the_rest_takes_the_defaults(self):
        """VK-36: a pack with only a font and one lint rule loads; every other section has its class's defaults, the theme and the review profile included."""
        with tempfile.TemporaryDirectory() as tmp:
            pack_in(Path(tmp), "X", {"schema": 1, "font_family": "Foo", "lint": {"source_line": True}}, "X_name")
            pack = JsonNichePackLoader(Path(tmp)).load("X")
        self.assertEqual((pack.font_family, pack.lint.source_line, pack.lint.still_seconds, pack.theme, pack.review), ("Foo", True, None, Theme(), ReviewProfile()))

    def test_the_amn_8_pack_carries_what_the_code_used_to_hold(self):
        """VK-36 (D-077): the pack of AMN-8 gives back the numbers the commands carried before: still picture 3 s, floor 26, 50 MiB cap, focus 0.5, -14 LUFS, the
        pauses of the old retime tool, the look of the default theme, and the words of the script template; all four lint rules are on."""
        pack = JsonNichePackLoader(ROOT).load("AMN-8")
        self.assertEqual((pack.lint.still_seconds, pack.lint.luma_floor, pack.lint.source_line, pack.lint.text_overlap), (3.0, 26.0, True, True))
        self.assertEqual((pack.assets.max_image_bytes, pack.focus_height, pack.loudness.lufs, pack.loudness.true_peak_db), (50 * 1024 * 1024, 0.5, -14.0, -1.5))
        self.assertEqual((pack.theme, pack.font_family, pack.join.fx, pack.join.seconds), (Theme(), "BeVietnamPro", "FX-11", 0.5))
        self.assertEqual((pack.voice.plan.sentence_gap, pack.voice.plan.scene_gap, pack.voice.plan.before_last), (0.45, 0.85, 1.1))
        self.assertEqual((pack.script.column, pack.script.dropped), (2, ("bỏ", "dropped")))

    def test_a_missing_pack_a_typo_a_bad_schema_two_packs_and_bad_values_are_errors_naming_the_file(self):
        """VK-36: no pack for the niche, a key nobody reads (a typo would leave a rule off), a wrong schema number, broken JSON, two folders for one niche and a value out
        of range are VidkitErrors that name the file and say how to fix it."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            loader = JsonNichePackLoader(tmp)
            (tmp / "Docs" / "Niches").mkdir(parents=True)
            with self.assertRaises(VidkitError) as cm:
                loader.load("X")
            self.assertIn("fix:", str(cm.exception))
            for data in ({"schema": 1, "lnt": {}}, {"schema": 1, "lint": {"stil_seconds": 3}}, {"schema": 2}, "{ nope", {"schema": 1, "voice": {"plan": {"lead": -1}}},
                         {"schema": 1, "loudness": {"lufs": 5}}, {"schema": 1, "lint": []}):
                pack_in(tmp, "X", data, "X_a")
                with self.assertRaises(VidkitError) as cm:
                    loader.load("X")
                self.assertIn("pack.json", str(cm.exception), data)
            pack_in(tmp, "X", {"schema": 1}, "X_b")
            with self.assertRaises(VidkitError) as cm:
                loader.load("X")
            self.assertIn("more than one", str(cm.exception))

    def test_a_pack_is_found_by_the_niche_name_before_the_underscore_only(self):
        """VK-36: the folder `AMN-8_Museum` serves niche `AMN-8` and not `AMN`; the voice plan and its `drop` list are read."""
        with tempfile.TemporaryDirectory() as tmp:
            pack_in(Path(tmp), "x", {"schema": 1, "voice": {"plan": {"scene_gap": 2.0, "drop": [3, 4]}}}, "AMN-8_Museum")
            loader = JsonNichePackLoader(Path(tmp))
            self.assertEqual(loader.load("AMN-8").voice.plan.scene_gap, 2.0)
            self.assertEqual(loader.load("AMN-8").voice.plan.drop, frozenset({3, 4}))
            with self.assertRaises(VidkitError):
                loader.load("AMN")


class TestMapPolicy(unittest.TestCase):
    def test_a_map_with_national_borders_or_the_forbidden_islands_is_refused(self):
        """VK-17 (D-022): with the AMN-8 policy a map config that draws the national borders layer or shows Hoàng Sa or Trường Sa gives one finding for each, in any
        letter case; a clean config and a niche with no policy give none."""
        policy = JsonNichePackLoader(ROOT).load("AMN-8").map
        checker = PolicyMapChecker(policy)
        found = checker.check({"layers": ["coastline", "Country_Borders"], "names": ["Hà Nội", "quần đảo Hoàng Sa", "SPRATLY ISLANDS"]}, "SC-4")
        self.assertEqual(sorted(f.code for f in found), ["MAP-LAYER", "MAP-NAME", "MAP-NAME"])
        self.assertTrue(all(f.scene == "SC-4" for f in found))
        self.assertEqual(checker.check({"layers": ["coastline", "provinces"], "names": ["Hà Nội", "Thanh Hóa"]}), [])
        self.assertEqual(PolicyMapChecker(MapPolicy()).check({"layers": ["country_borders"], "names": ["Hoàng Sa"]}), [])
