"""Module tests for `scene_schema` and `video-describe` (D-178, VK-98)."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

from vidkit.core import VidkitError
from vidkit.project.impl.cli import main
from vidkit.project.impl.scene_schema import (
    describe_markdown,
    describe_text,
    scene_file_schema,
    scene_schema,
)

REPO = Path(__file__).resolve().parents[5]


def _type_ok(value: object, expected: str) -> bool:
    if expected == "string":
        return isinstance(value, str)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "array":
        return isinstance(value, list)
    if expected == "object":
        return isinstance(value, dict)
    return True


def _validate(value: object, schema: dict, path: str = "$") -> list[str]:
    if not schema:
        return []
    if "const" in schema and value != schema["const"]:
        return [f"{path}: expected {schema['const']!r}, got {value!r}"]
    if "enum" in schema and value not in schema["enum"]:
        return [f"{path}: {value!r} not in {schema['enum']}"]
    if "type" in schema and not _type_ok(value, schema["type"]):
        return [f"{path}: expected {schema['type']}, got {type(value).__name__}"]
    if "anyOf" in schema and not any(not _validate(value, sub, path) for sub in schema["anyOf"]):
        return [f"{path}: did not match anyOf"]
    if "allOf" in schema:
        for branch in schema["allOf"]:
            if "if" in branch and "then" in branch:
                if not _validate(value, branch["if"], path):
                    errs = _validate(value, branch["then"], path)
                    if errs:
                        return errs
            else:
                errs = _validate(value, branch, path)
                if errs:
                    return errs
    if isinstance(value, list):
        if "minItems" in schema and len(value) < schema["minItems"]:
            return [f"{path}: too few items"]
        if "maxItems" in schema and len(value) > schema["maxItems"]:
            return [f"{path}: too many items"]
        if "items" in schema and isinstance(schema["items"], dict):
            for idx, item in enumerate(value):
                errs = _validate(item, schema["items"], f"{path}[{idx}]")
                if errs:
                    return errs
    if isinstance(value, dict):
        for req in schema.get("required", ()):
            if req not in value:
                return [f"{path}: missing required key {req!r}"]
        props = schema.get("properties", {})
        addl = schema.get("additionalProperties", True)
        for k, v in value.items():
            if k in props:
                errs = _validate(v, props[k], f"{path}.{k}")
                if errs:
                    return errs
            elif addl is False:
                return [f"{path}: unexpected property {k!r}"]
            elif isinstance(addl, dict):
                errs = _validate(v, addl, f"{path}.{k}")
                if errs:
                    return errs
    return []


class TestSceneSchema(unittest.TestCase):
    """VK-98: verify generated schemas, `KEYS.md`, real project validation, and `video-describe`."""

    def test_generated_files_are_up_to_date(self):
        scenes_path = REPO / "tools" / "vidkit" / "docs" / "schema" / "scenes.schema.json"
        scene_path = REPO / "tools" / "vidkit" / "docs" / "schema" / "scene.schema.json"
        keys_path = REPO / "tools" / "vidkit" / "docs" / "fx" / "KEYS.md"

        self.assertEqual(json.loads(scenes_path.read_text(encoding="utf-8")), scene_file_schema())
        self.assertEqual(json.loads(scene_path.read_text(encoding="utf-8")), scene_schema())
        self.assertEqual(keys_path.read_text(encoding="utf-8"), describe_markdown())

    def test_vk98_the_key_dictionary_describes_the_timeline_layer_and_offers_no_say_moment(self):
        """VK-98 (review of 2026-12-14): `KEYS.md` is titled for the layer of `timeline.json`, says that times count from the clip start, and its `target_span` does not offer a `{"say": ...}` moment, which the timeline refuses."""
        text = describe_markdown()
        self.assertTrue(text.startswith("# Từ điển khóa của một lớp (`layer` trong `timeline.json`)"))
        self.assertIn("giây tính từ đầu clip", text)
        row = next(line for line in text.splitlines() if line.startswith("| `target_span`"))
        self.assertIn("bị từ chối", row)
        self.assertNotIn("hoặc mốc", row)

    def test_real_projects_match_the_schema(self):
        schema = scene_file_schema()
        scene_files = sorted((REPO / "Docs").rglob("scenes.json"))
        self.assertGreater(len(scene_files), 0)
        for path in scene_files:
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(_validate(data, schema), [], f"{path} failed schema validation")
        self.assertEqual(_validate({"scenes": [{"include": "scenes/SC-1.json", "comment": "note"}]}, schema), [])

    def test_describe_unknown_effect_names_the_known_ones(self):
        text, data = describe_text("FX-01")
        self.assertIn("picture", text)
        self.assertEqual(data["target"], "FX-01")

        sec_text, sec_data = describe_text("top")
        self.assertIn("scenes", sec_text)
        self.assertEqual(sec_data["target"], "top")

        self.assertEqual(main(["video-describe", "FX-01", "--json"]), 0)
        self.assertEqual(main(["video-describe", "--all"]), 0)

        with self.assertRaises(VidkitError) as ctx:
            describe_text("FX-99")
        msg = str(ctx.exception)
        self.assertIn("FX-01", msg)
        self.assertIn("FX-29", msg)
