"""Integration tests for Remotion HistoricalMap bridge: offline rendering, repeatability, EN/VI localization, and RGBA (VK-92)."""
from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from vidkit.core import validate_bridge_manifest
from vidkit.media import ContentAddressedMotionCache, RemotionMotionRenderer
from vidkit.project import JsonNichePackLoader, serialize_pack_tokens

REPO = Path(__file__).resolve().parents[4]
REMOTION_DIR = REPO / "tools" / "vidkit" / "remotion"


@unittest.skipUnless(
    shutil.which("node") is not None and (REMOTION_DIR / "node_modules").is_dir(),
    "requires local Node.js and tools/vidkit/remotion/node_modules",
)
class TestRemotionHistoricalMapIntegration(unittest.TestCase):
    def _sample_request(self, lang: str = "en", alpha: str = "opaque", frames: int = 4) -> dict:
        pack = JsonNichePackLoader(REPO).load("AMN-8")
        return {
            "component": "HistoricalMap",
            "component_version": "1.0.0",
            "width": 640,
            "height": 360,
            "fps": 10.0,
            "frames": frames,
            "alpha": alpha,
            "lang": lang,
            "theme_pack": serialize_pack_tokens(pack),
            "props": {
                "window": [37.5, 146.5, 9.5, 59.6],
                "title": {"en": "A Multi-Stage Relay", "vi": "Hành Trình Tiếp Sức"},
                "zones": [{"id": "z1", "lon": 66.98, "lat": 39.65, "radiusDeg": 6.5}],
                "routes": [
                    {
                        "id": "r1",
                        "tier": "gold",
                        "points": [[47.13, 34.39], [66.98, 39.65], [108.94, 34.27], [135.81, 34.69]],
                    }
                ],
                "stops": [
                    {"id": "s1", "lon": 47.13, "lat": 34.39, "name": "TAQ-E BOSTAN"},
                    {"id": "s2", "lon": 135.81, "lat": 34.69, "name": {"en": "NARA", "vi": "NARA"}},
                ],
            },
        }

    def test_historical_map_renders_deterministic_sequence_rgba_and_vi_localization_offline(self) -> None:
        """VK-92, VK-91: Remotion HistoricalMap renders repeatable PNG sequences, EN/VI stills, layout_boxes and straight RGBA offline."""
        renderer = RemotionMotionRenderer(REMOTION_DIR)
        self.assertEqual(renderer.component_version("HistoricalMap"), "1.0.0")

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cache = ContentAddressedMotionCache(root / "cache", renderer)
            req = self._sample_request(lang="en", alpha="straight_rgba", frames=3)
            seq_a = cache.resolve_sequence(req)
            manifest = validate_bridge_manifest(json.loads((seq_a / "bridge-manifest.json").read_text(encoding="utf-8")))
            self.assertEqual((manifest["frames"], manifest["alpha"], manifest["frame_index_base"]), (3, "straight_rgba", 0))
            self.assertGreaterEqual(len(manifest["layout_boxes"]), 4)

            with Image.open(seq_a / "000002.png") as im:
                self.assertEqual(im.mode, "RGBA")
                self.assertEqual(im.getpixel((2, 2))[3], 0)

            # Second fresh render produces identical pixel data (deterministic frame-driven rendering)
            seq_b = root / "fresh_b"
            renderer.render_sequence({**req, "assets_meta": []}, seq_b)
            with Image.open(seq_a / "000002.png") as a_im, Image.open(seq_b / "000002.png") as b_im:
                self.assertEqual(a_im.tobytes(), b_im.tobytes())

            # Localized Vietnamese still differs visually from English still in the title region
            still_en = renderer.render_still(req, root / "en.png", frame=2)
            still_vi = renderer.render_still({**req, "lang": "vi"}, root / "vi.png", frame=2)
            with Image.open(still_en) as en_im, Image.open(still_vi) as vi_im:
                self.assertNotEqual(en_im.crop((20, 10, 260, 90)).tobytes(), vi_im.crop((20, 10, 260, 90)).tobytes())


if __name__ == "__main__":
    unittest.main()
