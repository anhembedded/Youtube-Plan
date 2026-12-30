"""Module tests for SceneFileReader catalogue validation, two-way AST parity, and defaults (D-178, VK-98)."""
from __future__ import annotations

import ast
import json
import tempfile
import unittest
from pathlib import Path

from vidkit.core import Reporter, VidkitError
from vidkit.project.impl.scene_file_reader import SceneFileReader, parse_layer_spec
from vidkit.project.models.scene_keys import COMMON_LAYER_KEYS, FX_KEYS, fx_keys

IMPL = Path(__file__).resolve().parents[3] / "vidkit" / "project" / "impl"
REPO = Path(__file__).resolve().parents[5]

FACTORY_FX = {
    "CinematicFullbleedFactory": ("cinematic-fullbleed",),
    "_depth_layers": ("cinematic-fullbleed",),
    "PushFactory": ("FX-01",),
    "PanFactory": ("FX-02",),
    "SpotlightFactory": ("FX-03",),
    "BracketFactory": ("FX-04",),
    "LoupeFactory": ("FX-05",),
    "SplitFactory": ("FX-06",),
    "CardFactory": ("FX-07", "FX-09", "FX-10"),
    "JourneyFactory": ("FX-08",),
    "plate_options": ("FX-08",),
    "TimelineFactory": ("FX-15",),
    "GridFactory": ("FX-16",),
    "FootageFactory": ("FX-17",),
    "GroupFactory": ("group",),
    "remapper_of": ("FX-17",),
    "TrackFactory": ("FX-18",),
    "SourceTagFactory": ("FX-19",),
    "DatelineFactory": ("FX-20",),
    "EndCardFactory": ("FX-21",),
    "ObjectCaptionFactory": ("FX-22",),
    "MiniMapFactory": ("FX-23",),
    "DocumentHighlightFactory": ("FX-24",),
    "ArtilleryFlashFactory": ("FX-25",),
    "NightGradeFactory": ("FX-26",),
    "SonarRingsFactory": ("FX-27",),
    "CellGridFactory": ("FX-28",),
    "EditorialTitleFactory": ("FX-29",),
    "AdjustFactory": ("adjust",),
    "EffectFactory": ("effect",),
    "ParticlesFactory": ("particles",),
    "WarpFactory": ("warp",),
    "ComicPanelFactory": ("comic-panel",),
    "_polygon": ("comic-panel",),
    "_panel_spec": ("comic-panel",),
    "ComicMotionFactory": ("comic-motion",),
    "ComicBubbleFactory": ("comic-bubble",),
    "_target_span": ("comic-bubble",),
    "ComicSfxFactory": ("comic-sfx",),
    "ComicManpuFactory": ("comic-manpu",),
    "ComicFxFactory": ("comic-fx",),
}

EXEMPT = {"comment", "$schema", "schema", "map", "source", "span", "fx", "source_y", "source_column", "scale_bar", "graticule", "sources"}


class _RecordingReporter(Reporter):
    def __init__(self) -> None:
        self.warnings: list[str] = []

    def info(self, message: str) -> None:
        pass

    def warn(self, message: str) -> None:
        self.warnings.append(message)


def _str_const(node: ast.AST) -> str | None:
    return node.value if isinstance(node, ast.Constant) and isinstance(node.value, str) else None


def _keys_in_node(node: ast.AST) -> set[str]:
    found: set[str] = set()
    for sub in ast.walk(node):
        if isinstance(sub, ast.Call):
            if isinstance(sub.func, ast.Attribute) and sub.func.attr == "get" and sub.args:
                if s := _str_const(sub.args[0]):
                    found.add(s)
            if isinstance(sub.func, ast.Name) and sub.func.id == "options_of":
                for kw in sub.keywords:
                    if kw.arg in ("numbers", "pairs", "colours") and isinstance(kw.value, (ast.Tuple, ast.List)):
                        found.update(s for el in kw.value.elts if (s := _str_const(el)))
        elif isinstance(sub, ast.Subscript) and isinstance(sub.ctx, ast.Load):
            if s := _str_const(sub.slice):
                found.add(s)
        elif isinstance(sub, ast.Compare):
            if any(isinstance(op, ast.In) for op in sub.ops) and (s := _str_const(sub.left)):
                found.add(s)
        elif isinstance(sub, ast.For) and isinstance(sub.iter, ast.Tuple):
            for el in sub.iter.elts:
                if s := _str_const(el):
                    found.add(s)
                elif isinstance(el, ast.Tuple) and el.elts and (s := _str_const(el.elts[0])):
                    found.add(s)
    return found


def _collect_factory_reads() -> dict[str, set[str]]:
    by_fx: dict[str, set[str]] = {fx: set() for fx, _ in FX_KEYS}
    for fname in ("layer_factories.py", "card_factory.py", "gap_factories.py", "plate_options.py", "caption_factories.py", "adjust_factory.py", "effect_factory.py", "particles_factory.py", "footage_factory.py", "footage_remap.py", "warp_factory.py", "group_factory.py", "comic_factories.py", "cinematic_factory.py"):
        tree = ast.parse((IMPL / fname).read_text(encoding="utf-8"))
        for node in tree.body:
            if isinstance(node, (ast.ClassDef, ast.FunctionDef)) and node.name in FACTORY_FX:
                keys = _keys_in_node(node)
                for fx in FACTORY_FX[node.name]:
                    by_fx[fx] |= keys
    return by_fx


def _collect_reader_fx_reads() -> dict[str, set[str]]:
    by_fx: dict[str, set[str]] = {fx: set() for fx, _ in FX_KEYS}
    tree = ast.parse((IMPL / "scene_file_reader.py").read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.If) and isinstance(node.test, ast.Compare):
            if isinstance(node.test.left, ast.Name) and node.test.left.id == "fx":
                fxs = [s for c in node.test.comparators for el in (c.elts if isinstance(c, (ast.Tuple, ast.List)) else [c]) if (s := _str_const(el))]
                keys = _keys_in_node(ast.Module(body=node.body, type_ignores=[]))
                for fx in fxs:
                    if fx in by_fx:
                        by_fx[fx] |= keys
        elif isinstance(node, ast.FunctionDef) and node.name in ("_build_timeline_spec", "_build_footage_spec"):
            target = "FX-15" if "timeline" in node.name else "FX-17"
            by_fx[target] |= _keys_in_node(node)
    return by_fx


class TestSceneKeyCatalogue(unittest.TestCase):
    """VK-98: verify 21 real projects, wrong-type errors, two-way AST parity, and defaults."""

    def test_regression_real_projects_have_only_the_known_warnings(self):
        """VK-98: incident of 2026-11-29 (D-178) & D-251 (OPT-B): the 23 real FX-01 `focus` unknown keys now fail loudly as errors."""
        reader = SceneFileReader()
        unknown_errors: list[str] = []
        for path in sorted((REPO / "Docs" / "Niches").glob("**/produce/VP-*/scenes.json")):
            proj = json.loads((path.parent / "project.json").read_text(encoding="utf-8"))
            rep = _RecordingReporter()
            try:
                reader.read(path, proj.get("lang", "en"), reporter=rep)
            except VidkitError as exc:
                for line in str(exc).splitlines():
                    if "unknown key" in line:
                        unknown_errors.append(f"{path.parent.name}:{line}")
            for w in rep.warnings:
                self.assertNotIn("should be", w, f"{path.name}: {w}")
        self.assertEqual(len(unknown_errors), 23, unknown_errors)
        self.assertTrue(all("unknown key 'focus'" in e for e in unknown_errors), unknown_errors)

    def test_regression_a_wrong_type_is_a_reported_error_not_a_traceback(self):
        """VK-42, VK-98: D-178 review, 2026-11-29: wrong value types on converted keys raise VidkitError with fix, not ValueError."""
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "scenes.json"
            data = {
                "pictures": {"VA-01": "a.png"},
                "scenes": [{
                    "name": "SC-1",
                    "cameras": {"c1": {"picture": "VA-01", "keys": [{"t": 0, "x": "a", "y": 0.5, "w": 1.0}]}},
                    "layers": [{"fx": "FX-03", "camera": "c1", "box": [0, 0, 1, 1], "dim": "x"}],
                }],
            }
            p.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(VidkitError) as ctx:
                SceneFileReader().read(p, "en")
            msg = str(ctx.exception)
            self.assertIn("dim", msg)
            self.assertIn("x", msg)
            self.assertIn("fix:", msg)

    def test_every_key_the_code_reads_is_in_the_catalogue_and_back(self):
        common = {k.name for k in COMMON_LAYER_KEYS}
        fac = _collect_factory_reads()
        rdr = _collect_reader_fx_reads()
        for fx, specs in FX_KEYS:
            cat = {k.name for k in specs}
            reads = (fac[fx] | rdr[fx]) - EXEMPT - common
            # Factory/reader reads that are not in catalogue
            missing_in_cat = reads - cat
            # Ignore internal helper keys like "start", "until", "kind", "layers", "names", "opacity" in sub-dicts
            sub_keys = {"start", "until", "kind", "layers", "names", "still_only", "on"}
            if fx in ("FX-07", "FX-10"):
                sub_keys |= {"question", "options", "answer"}
            if fx == "FX-10":
                sub_keys |= {"backdrop"}
            if fx == "FX-09":
                sub_keys |= {"camera", "box", "backdrop", "card"}
            if fx == "warp":
                sub_keys |= {"at", "to", "speed", "wavelength", "amplitude"}
            if fx == "cinematic-fullbleed":
                sub_keys |= {"easing", "role", "parallax_px", "opacity", "blur_px"}
            if fx == "FX-18":
                sub_keys |= {"colour", "snap", "width", "head", "linger", "tail"}
            self.assertEqual(missing_in_cat - sub_keys, set(), f"{fx} code reads missing in catalogue")
            missing_in_code = cat - (fac[fx] | rdr[fx]) - EXEMPT
            self.assertEqual(missing_in_code, set(), f"{fx} catalogue keys not read by code")

    def test_catalogue_defaults_match_the_specs(self):
        for fx, specs in FX_KEYS:
            spec = parse_layer_spec({"fx": fx})
            if type(spec).__name__ == "BaseLayerSpec":
                continue
            for k in specs:
                if k.default is not None and hasattr(spec, k.name):
                    val = getattr(spec, k.name)
                    expected = tuple(k.default) if isinstance(val, tuple) and isinstance(k.default, list) else k.default
                    self.assertEqual(val, expected, f"{fx}.{k.name}: {val!r} != {expected!r}")
