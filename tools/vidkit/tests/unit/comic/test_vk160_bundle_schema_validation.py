import json
from pathlib import Path
import tempfile
import unittest

from PIL import Image

from vidkit.assets import FileCharacterBundleSource
from vidkit.comic import CharacterBundleSource, ComicError


class TestVk160BundleSchemaValidation(unittest.TestCase):
    def test_vk160_file_bundle_source_loads_valid_bundle_and_rejects_missing(self):
        """VK-160: FileCharacterBundleSource loads schema-valid bundle with Path ref_plates and raises ComicError on missing."""
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            g_dir = root / "gemma"
            (g_dir / "ref_plates").mkdir(parents=True)
            plate = g_dir / "ref_plates" / "beat1.png"
            Image.new("RGB", (16, 9), (100, 120, 140)).save(plate)
            (g_dir / "profile.json").write_text(json.dumps({
                "schema_version": "1.0",
                "char_id": "gemma",
                "display_name": "Gemma",
                "height_cm": 164.0,
                "heads_tall": 7.25,
                "footwear_cm": 3.0,
                "palette": {"hair_pink": [255, 41, 157]},
                "ref_plates": ["ref_plates/beat1.png"],
            }), encoding="utf-8")
            (g_dir / "voice.json").write_text(json.dumps({
                "provider": "elevenlabs",
                "voice_preset": "Jessica - Playful, Bright, Warm",
            }), encoding="utf-8")
            (g_dir / "signature_fx.json").write_text(json.dumps([
                {"name": "panic-shift", "kind": "color_shift", "params": {"opacity": 0.28}},
            ]), encoding="utf-8")

            src = FileCharacterBundleSource(root)
            self.assertIsInstance(src, CharacterBundleSource)
            self.assertEqual(src.list_ids(), ("gemma",))
            bundle = src.load("gemma")
            self.assertEqual(bundle.profile.height_cm, 164.0)
            self.assertEqual(bundle.profile.heads_tall, 7.25)
            self.assertEqual(bundle.profile.ref_plate_paths, (plate,))
            self.assertEqual(bundle.signature_fx[0].name, "panic-shift")

            with self.assertRaises(ComicError):
                src.load("missing")
