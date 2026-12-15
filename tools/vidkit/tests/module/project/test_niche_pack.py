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

    def test_vk177_a_pack_may_carry_looks_easings_and_defaults(self):
        """VK-177: `looks`, `easings` and `defaults` of `pack.json` load into the pack as plain tables; a table of the wrong kind is refused naming the file."""
        with tempfile.TemporaryDirectory() as tmp:
            pack_in(Path(tmp), "X", {"schema": 1, "looks": {"warm": {"tint": [255, 170, 80], "tint_amount": 0.2}}, "easings": {"snap": "bezier(0.2,0,0,1)"},
                                     "defaults": {"effect": {"strength": 0.8}}}, "X_name")
            pack = JsonNichePackLoader(Path(tmp)).load("X")
            self.assertEqual((pack.looks, pack.easings, pack.defaults), ({"warm": {"tint": (255, 170, 80), "tint_amount": 0.2}}, {"snap": "bezier(0.2,0,0,1)"}, {"effect": {"strength": 0.8}}))
            self.assertEqual((NichePack("N").looks, NichePack("N").easings, NichePack("N").defaults), ({}, {}, {}))
            pack_in(Path(tmp), "X", {"schema": 1, "looks": ["warm"]}, "X_name")
            with self.assertRaises(VidkitError) as caught:
                JsonNichePackLoader(Path(tmp)).load("X")
            self.assertIn("pack.json", str(caught.exception))

    def test_a_pack_may_set_the_pacing_rules_and_the_defaults_hold_without_them(self):
        """VK-65: `pacing` of a pack sets the seconds of each kind of pause, the longest stretch of speech and the gap that ends a stretch; without it the rules of `PacingRules` apply;
        a limit of 0 is refused naming the file."""
        with tempfile.TemporaryDirectory() as tmp:
            pack_in(Path(tmp), "X", {"schema": 1, "pacing": {"long": [2.0, 4.0], "longest_speech": 20}}, "X_name")
            pack = JsonNichePackLoader(Path(tmp)).load("X")
            self.assertEqual((pack.pacing.long, pack.pacing.longest_speech, pack.pacing.short), ((2.0, 4.0), 20.0, (0.3, 0.8)))
            pack_in(Path(tmp), "X", {"schema": 1, "pacing": {"run_break": 0}}, "X_name")
            with self.assertRaises(VidkitError) as caught:
                JsonNichePackLoader(Path(tmp)).load("X")
            self.assertIn("pack.json", str(caught.exception))

    def test_a_pack_may_set_theme_visual_identity_properties(self):
        """VK-67, VK-42: a pack may configure new theme visual identity properties; unknown theme keys or invalid values raise VidkitError naming pack.json with fix."""
        with tempfile.TemporaryDirectory() as tmp:
            pack_in(Path(tmp), "X", {
                "schema": 1,
                "theme": {
                    "card_style": "label",
                    "corner_radius": 0,
                    "panel_opacity": 1.0,
                    "pulse": False,
                    "paper": [243, 240, 233],
                    "ink": [31, 31, 33],
                    "accent_deep": [150, 122, 52],
                    "patina": [104, 114, 98],
                    "rule": [120, 120, 118],
                    "rule_weight": 2,
                    "subtitle_text": [240, 240, 240],
                    "subtitle_stroke": [15, 15, 15],
                    "caps_tracking": 0.15,
                    "source_testimony": [36, 59, 85],
                    "source_record": [140, 74, 47],
                    "source_photo": [70, 68, 62],
                    "source_today": [84, 102, 86],
                }
            }, "X_niche")
            pack = JsonNichePackLoader(Path(tmp)).load("X")
            self.assertEqual(pack.theme.card_style, "label")
            self.assertEqual(pack.theme.corner_radius, 0)
            self.assertEqual(pack.theme.panel_opacity, 1.0)
            self.assertFalse(pack.theme.pulse)
            self.assertEqual(pack.theme.paper, (243, 240, 233))
            self.assertEqual(pack.theme.ink, (31, 31, 33))
            self.assertEqual(pack.theme.rule_weight, 2)
            self.assertEqual(pack.theme.subtitle_text, (240, 240, 240))
            self.assertEqual(pack.theme.caps_tracking, 0.15)
            self.assertEqual(pack.theme.source_testimony, (36, 59, 85))

            # Unknown theme key
            pack_in(Path(tmp), "X", {"schema": 1, "theme": {"unknown_prop": 123}}, "X_niche")
            with self.assertRaises(VidkitError) as cm:
                JsonNichePackLoader(Path(tmp)).load("X")
            self.assertIn("pack.json", str(cm.exception))
            self.assertIn("unknown_prop", str(cm.exception))
            self.assertIn("fix:", str(cm.exception))

            # Invalid card_style value
            pack_in(Path(tmp), "X", {"schema": 1, "theme": {"card_style": "invalid_style"}}, "X_niche")
            with self.assertRaises(VidkitError) as cm:
                JsonNichePackLoader(Path(tmp)).load("X")
            self.assertIn("pack.json", str(cm.exception))
            self.assertIn("fix:", str(cm.exception))

    def test_the_amn_8_pack_carries_what_the_code_used_to_hold(self):
        """VK-36 (D-077): the pack of AMN-8 gives back the numbers the commands carried before: still picture 3 s, floor 26, 50 MiB cap, focus 0.5, -14 LUFS, -2.0 dBTP, the
        pauses of the old retime tool, the look of the default theme, and the words of the script template; all four lint rules are on."""
        pack = JsonNichePackLoader(ROOT).load("AMN-8")
        self.assertEqual((pack.lint.still_seconds, pack.lint.luma_floor, pack.lint.source_line, pack.lint.text_overlap), (3.0, 26.0, True, True))
        self.assertEqual((pack.assets.max_image_bytes, pack.focus_height, pack.loudness.lufs, pack.loudness.true_peak_db), (50 * 1024 * 1024, 0.5, -14.0, -2.0))      # true peak target -2.0 since 2026-11-16 (D-132: louder music raised the peak above -1.0 at -1.5); it only tightens
        self.assertEqual((pack.font_family, pack.join.fx, pack.join.seconds), ("BeVietnamPro", "FX-11", 0.5))
        self.assertEqual((pack.bed_below_db, pack.bed_default_db, pack.sfx_gain_db), ((-10.0, 26.0), 6.0, 6.0))      # D-156 (owner 2026-11-25): default 6 dB under the voice, range -10 to 26, the level of AMN-13; replaces D-135, D-138 for AMN-8
        self.assertEqual(pack.theme, Theme(background=(171, 171, 171), accent=(197, 160, 89), text=(232, 223, 201), stroke=(43, 46, 52),
                                           paper=(243, 234, 216), ink=(13, 15, 18), accent_deep=(87, 73, 53), patina=(127, 140, 141),
                                           source_record=(122, 31, 31), rule=(120, 120, 118), card_style="label", corner_radius=0, panel_opacity=1.0, pulse=False))
        self.assertEqual(pack.fonts, {"sans": "BeVietnamPro-Regular.ttf", "sans_bold": "BeVietnamPro-Bold.ttf", "serif": "SourceSerif4-Regular.ttf",
                                      "serif_semibold": "SourceSerif4-Semibold.ttf", "serif_italic": "SourceSerif4-It.ttf", "display": "Cinzel[wght].ttf"})
        self.assertEqual((pack.voice.plan.sentence_gap, pack.voice.plan.scene_gap, pack.voice.plan.before_last), (0.45, 1.6, 2.0))  # D-140: scene gap 1.6, before the last 2.0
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

    def test_national_borders_are_allowed_in_vietnamese_and_english_cuts(self):
        """VK-17 (D-084, D-159): the AMN-8 policy lets maps in Vietnamese (`vi`) and English (`en`) draw land borders; unknown languages and cuts with no language
        still get the finding, and the islands stay forbidden in every language."""
        checker = PolicyMapChecker(JsonNichePackLoader(ROOT).load("AMN-8").map)
        config = {"layers": ["coastline", "country_borders"], "names": ["Việt Nam", "Hoàng Sa"]}
        for allowed in ("vi", "en"):
            self.assertEqual([f.code for f in checker.check(config, "SC-6", allowed)], ["MAP-NAME"])
        for lang in ("fr", None):
            self.assertEqual(sorted(f.code for f in checker.check(config, "SC-6", lang)), ["MAP-LAYER", "MAP-NAME"])


class TestPackValueChecks(unittest.TestCase):
    """Gaps found by the independent review of task V (D-070, D-082): a wrong kind of value must not leave a rule off silently."""

    def fails(self, data, key):
        with tempfile.TemporaryDirectory() as tmp:
            pack_in(Path(tmp), "X", {"schema": 1, **data}, "X_a")
            with self.assertRaises(VidkitError) as cm:
                JsonNichePackLoader(Path(tmp)).load("X")
        self.assertIn("pack.json", str(cm.exception), data)
        self.assertIn(key, str(cm.exception), data)

    def test_regression_a_string_for_a_list_or_a_number_for_text_or_a_bool_for_a_number_is_refused(self):
        """Review of V (2026-11-12): `forbidden_layers` written as a string loaded and the map ban turned off (it iterated characters); strings for numbers, numbers for
        text, a bool for a number and a list for a scalar all loaded and failed late. Each is now a VidkitError naming the key."""
        self.fails({"map": {"forbidden_layers": "country_borders"}}, "forbidden_layers")
        self.fails({"script": {"dropped": "bỏ"}}, "dropped")
        self.fails({"voice": {"abbreviations": "Mr."}}, "abbreviations")
        self.fails({"font_family": 5}, "font_family")
        self.fails({"join": {"seconds": "0.5"}}, "seconds")
        self.fails({"subtitles": {"highlight": "false"}}, "highlight")
        self.fails({"lint": {"still_seconds": "3"}}, "still_seconds")
        self.fails({"lint": {"still_seconds": True}}, "still_seconds")
        self.fails({"focus_height": [0.5]}, "focus_height")
        self.fails({"bed_below_db": [26]}, "bed_below_db")
        self.fails({"bed_below_db": "26"}, "bed_below_db")
        self.fails({"script": {"column": "2"}}, "column")

    def test_values_that_cannot_work_are_refused_with_the_key(self):
        """VK-36: a focus outside the frame, a step of 0, a negative limit or cap, an inverted bed range and a join fx written as a number are refused."""
        self.fails({"focus_height": 5}, "focus_height")
        self.fails({"sheet_step": 0}, "sheet_step")
        self.fails({"lint": {"still_seconds": -1}}, "still_seconds")
        self.fails({"assets": {"max_image_bytes": -5}}, "max_image_bytes")
        self.fails({"bed_below_db": [30, 26]}, "bed_below_db")
        self.fails({"subtitles": {"bottom": 1.5}}, "bottom")
        self.fails({"join": {"fx": 11}}, "fx")

    def test_a_pattern_that_does_not_compile_or_can_take_for_ever_is_refused(self):
        """VK-36: `^## (2` is an invalid pattern and `(a+)+$` repeats a group that repeats (it hung the matcher for minutes); both are VidkitErrors naming the key."""
        self.fails({"script": {"heading": "^## (2"}}, "heading")
        self.fails({"script": {"name_pattern": "(a+)+$"}}, "name_pattern")

    def test_a_niche_name_that_is_empty_or_leaves_the_folder_is_refused(self):
        """VK-36: an empty name (it matched every folder starting with `_`) and a name with `/` or `..` are not niche names."""
        with tempfile.TemporaryDirectory() as tmp:
            pack_in(Path(tmp), "x", {"schema": 1}, "_x")
            for name in ("", "../X", "a/b", ".hidden"):
                with self.assertRaises(VidkitError):
                    JsonNichePackLoader(Path(tmp)).load(name)

    def test_a_pack_may_set_custom_font_roles_and_niche_dir(self):
        """VK-68: a pack may declare fonts per role, and niche_dir is recorded."""
        with tempfile.TemporaryDirectory() as tmp:
            pack_in(Path(tmp), "X", {"schema": 1, "fonts": {"serif": "SourceSerif4-Regular.ttf"}})
            pack = JsonNichePackLoader(Path(tmp)).load("X")
            self.assertEqual(pack.fonts, {"serif": "SourceSerif4-Regular.ttf"})
            self.assertEqual(pack.niche_dir, Path(tmp) / "Docs" / "Niches" / "X")

    def test_a_pack_with_invalid_fonts_configuration_is_refused(self):
        """VK-68: unknown role, empty font file or non-dict fonts is rejected naming key."""
        self.fails({"fonts": {"fraktur": "font.ttf"}}, "fonts")
        self.fails({"fonts": "not_a_dict"}, "fonts")
        self.fails({"fonts": {"serif": ""}}, "fonts.serif")

    def test_a_pack_may_configure_and_validate_vk84_lint_settings(self):
        """VK-84: lint.footage_fit and lint.sound_max_offset_db load cleanly and reject invalid values naming pack.json."""
        with tempfile.TemporaryDirectory() as tmp:
            pack_in(Path(tmp), "X", {
                "schema": 1,
                "lint": {"footage_fit": "contain", "sound_max_offset_db": {"SFX-25": -27.0}},
            })
            pack = JsonNichePackLoader(Path(tmp)).load("X")
            self.assertEqual(pack.lint.footage_fit, "contain")
            self.assertEqual(pack.lint.sound_max_offset_db, {"SFX-25": -27.0})
        self.fails({"lint": {"footage_fit": "stretch"}}, "footage_fit")
        self.fails({"lint": {"sound_max_offset_db": {"SFX-25": "loud"}}}, "sound_max_offset_db")
        self.fails({"lint": {"sound_max_offset_db": {"SFX-25": True}}}, "sound_max_offset_db")

    def test_lint_rules_wires_footage_fit_when_pack_sets_it(self):
        """VK-84: lint_rules includes FootageFitRule when pack.lint.footage_fit is set and omits it when None."""
        from vidkit.project.models.niche_pack import LintSettings
        from vidkit.project.impl.video_build_cli import lint_rules
        with_fit = lint_rules(NichePack("X", lint=LintSettings(footage_fit="contain")), None)
        without_fit = lint_rules(NichePack("X", lint=LintSettings()), None)
        self.assertIn("LINT-FOOTAGE-FIT", [r.code for r in with_fit])
        self.assertNotIn("LINT-FOOTAGE-FIT", [r.code for r in without_fit])

    def test_vk36_subtitles_portrait_loads_and_applies_only_to_portrait(self):
        """VK-36, D-186: optional subtitles_portrait overrides subtitles for height > width compositions while preserving landscape subtitles."""
        from types import SimpleNamespace
        from vidkit.project.impl.project_scene_builder import ProjectSceneBuilder
        with tempfile.TemporaryDirectory() as tmp:
            pack_in(Path(tmp), "X", {"schema": 1, "subtitles": {"size": 34, "bottom": 0.89}, "subtitles_portrait": {"size": 76, "bottom": 0.675, "max_chars": 40}})
            pack = JsonNichePackLoader(Path(tmp)).load("X")
            self.assertEqual((pack.subtitles.size, pack.subtitles_portrait.size, pack.subtitles_portrait.max_chars), (34, 76, 40))
            psb_syn = ProjectSceneBuilder(None, None, None, None, None, None, None, pack)
            scene = SimpleNamespace(name="SC-1", subtitles=True, subtitle_override=None)
            spec = SimpleNamespace(scenes=(scene,))
            land_s = psb_syn.subtitle_setup(spec, SimpleNamespace(width=1920, height=1080, lang="en", speech=True, folder=Path(".")))
            port_s = psb_syn.subtitle_setup(spec, SimpleNamespace(width=1080, height=1920, lang="en", speech=True, folder=Path(".")))
            self.assertEqual(land_s[0][2:4], (34, 0.89))
            self.assertEqual(port_s[0][2:4], (76, 0.675))
        self.fails({"subtitles_portrait": {"bottom": 1.2}}, "bottom")
        amn13 = JsonNichePackLoader(ROOT).load("AMN-13")
        self.assertIsNotNone(amn13.subtitles_portrait)
        psb = ProjectSceneBuilder(None, None, None, None, None, None, None, amn13)
        scene = SimpleNamespace(name="SC-1", subtitles=True, subtitle_override=None)
        spec = SimpleNamespace(scenes=(scene,))
        land = psb.subtitle_setup(spec, SimpleNamespace(width=1920, height=1080, lang="en", speech=True, folder=Path(".")))
        port = psb.subtitle_setup(spec, SimpleNamespace(width=1080, height=1920, lang="en", speech=True, folder=Path(".")))
        self.assertEqual(land[0][2:4], (amn13.subtitles.size, amn13.subtitles.bottom))
        self.assertEqual(port[0][2:4], (amn13.subtitles_portrait.size, amn13.subtitles_portrait.bottom))
