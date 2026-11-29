"""Module tests for the scene key catalogue (D-178, VK-98)."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

from vidkit.project import KeySpec, fx_keys
from vidkit.project.impl.scene_file_reader import fx_fields
from vidkit.project.models.scene_keys import (
    CAMERA_KEYS,
    CAMERA_KEY_KEYS,
    COMMON_LAYER_KEYS,
    FX_KEYS,
    KINDS,
    MUSIC_KEYS,
    SCENE_KEYS,
    SFX_KEYS,
    SUBTITLE_KEYS,
    TITLE_KEYS,
    TOP_KEYS,
)


class TestSceneKeys(unittest.TestCase):
    """VK-98: verify key catalogue completeness, types, uniqueness and Q-037 boundary."""

    def test_every_kind_is_known_and_bad_kind_is_refused(self):
        with self.assertRaises(ValueError):
            KeySpec("bad", "unknown_kind", "invalid")
        for _, keys in FX_KEYS:
            for spec in keys:
                self.assertIn(spec.kind, KINDS)

    def test_no_duplicate_key_in_any_table(self):
        tables = (TOP_KEYS, SCENE_KEYS, CAMERA_KEYS, CAMERA_KEY_KEYS, TITLE_KEYS, SUBTITLE_KEYS, SFX_KEYS, MUSIC_KEYS, COMMON_LAYER_KEYS)
        for table in tables:
            names = [k.name for k in table]
            self.assertEqual(len(names), len(set(names)))
        for fx, keys in FX_KEYS:
            names = [k.name for k in keys]
            self.assertEqual(len(names), len(set(names)), fx)

    def test_core_effects_cover_the_old_reader_lists(self):
        old = dict(fx_fields())
        for fx in ("FX-01", "FX-02", "FX-03", "FX-04", "FX-05", "FX-06", "FX-07"):
            self.assertGreaterEqual({k.name for k in fx_keys(fx)}, set(old[fx]), fx)

    def test_fx01_has_no_focus_key(self):
        """D-178 §3.1, Q-037: FX-01 must not accept `focus` because no code reads it."""
        self.assertNotIn("focus", {k.name for k in fx_keys("FX-01")})

    def test_rich_effects_cover_the_old_reader_lists(self):
        """D-178 §3.1: FX-08..29 cover every key from old `FX_FIELDS`."""
        old = dict(fx_fields())
        for fx in old:
            if fx not in ("FX-01", "FX-02", "FX-03", "FX-04", "FX-05", "FX-06", "FX-07"):
                self.assertGreaterEqual({k.name for k in fx_keys(fx)}, set(old[fx]), fx)

    def test_keys_found_in_real_projects_are_known(self):
        """D-178 §1, §3.2: every layer key across all real `scenes.json` (except FX-01 `focus`) is in `fx_keys`."""
        repo = Path(__file__).resolve().parents[5]
        common = {k.name for k in COMMON_LAYER_KEYS}
        for path in sorted((repo / "Docs" / "Niches").glob("**/produce/VP-*/scenes.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            for scene in data.get("scenes", []):
                if not isinstance(scene, dict) or "layers" not in scene:
                    continue
                for layer in scene.get("layers", []):
                    fx = layer.get("fx")
                    if not fx:
                        continue
                    known = common | {k.name for k in fx_keys(fx)}
                    for key in layer:
                        if fx == "FX-01" and key == "focus":
                            continue
                        self.assertIn(key, known, f"{path.name} {scene.get('name')} {fx}: {key}")
