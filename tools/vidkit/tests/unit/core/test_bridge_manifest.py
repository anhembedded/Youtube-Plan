"""Pure unit tests for renderer-independent bridge-manifest schema validation (VK-91)."""
from __future__ import annotations

import unittest

from vidkit.core import VidkitError, validate_bridge_manifest


def valid_manifest(frames: int = 4, alpha: str = "straight_rgba", fps: float = 10.0) -> dict:
    return {
        "schema_version": 1,
        "renderer": "remotion",
        "component": "HistoricalMap",
        "component_version": "1.0.0",
        "fps": fps,
        "width": 16,
        "height": 12,
        "frame_index_base": 0,
        "frames": frames,
        "duration_seconds": frames / fps,
        "alpha": alpha,
        "color_space": "srgb_bt709",
        "assets": [],
        "layout_boxes": [{"id": "title", "role": "title", "box": [0.05, 0.05, 0.45, 0.22]}],
    }


class TestBridgeManifestValidation(unittest.TestCase):
    def test_valid_manifest_passes_and_invalid_fields_fail_fast(self) -> None:
        """VK-91: bridge manifest enforces 0-based frame indexing, sRGB/BT.709, alpha mode, dimensions, duration and normalized boxes."""
        good = valid_manifest()
        self.assertEqual(validate_bridge_manifest(good)["alpha"], "straight_rgba")
        bad_cases = [
            {**good, "frame_index_base": 1},
            {**good, "alpha": "premultiplied"},
            {**good, "color_space": "rec2020"},
            {**good, "width": "bad"},
            {**good, "fps": "NaN_text"},
            {**good, "width": 0},
            {**good, "frames": 0},
            {**good, "duration_seconds": 99.0},
            {**good, "layout_boxes": [{"id": "x", "role": "title", "box": [0.8, 0.2, 0.4, 0.5]}]},
            {**good, "layout_boxes": [{"id": "x", "role": "title", "box": [-0.1, 0.2, 0.4, 0.5]}]},
        ]
        for bad in bad_cases:
            with self.subTest(bad=bad):
                with self.assertRaises(VidkitError) as caught:
                    validate_bridge_manifest(bad)
                self.assertIn("fix:", str(caught.exception))


if __name__ == "__main__":
    unittest.main()
