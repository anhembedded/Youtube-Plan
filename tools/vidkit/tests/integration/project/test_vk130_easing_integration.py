"""Integration: named easings and pack aliases through the real scene file, `--info` and `video-motion` (VK-130)."""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from vidkit.project.impl.cli import main

from ._vk_project_fixture import write_project
from .test_vk128_parenting_integration import REPO, _frame, _scenes


def _layer(ease: str) -> dict:
    return {"fx": "FX-01", "picture": "VA-01", "keys": [{"t": 0.0, "x": 0.0, "ease": ease}, {"t": 0.9, "x": 100.0}]}


class TestVk130EasingIntegration(unittest.TestCase):
    def test_vk130_info_names_the_curve_and_a_pack_alias_is_resolved(self):
        """VK-130: `--info` reports the easing class; `pack.easings` maps a house name to a catalogue curve."""
        with tempfile.TemporaryDirectory() as tmp:
            scenes = _scenes([_layer("settle")])
            scenes["pack"] = {"easings": {"settle": "out_back"}}
            root = write_project(Path(tmp) / "VP-999_e", scenes)
            code, env = _frame(root, 0.5)
            self.assertEqual(code, 0)
            self.assertEqual(env["frames"][0]["layers"][0]["detail"], "ease BackEasing")

    def test_vk130_motion_reports_a_higher_peak_for_a_sharper_curve(self):
        """VK-130: `video-motion` speed peak of `in_quint` is above that of `linear` over the same move."""
        peaks = {}
        for ease in ("linear", "in_quint"):
            with tempfile.TemporaryDirectory() as tmp:
                root = write_project(Path(tmp) / "VP-999_m", _scenes([_layer(ease)]))
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    code = main(["video-motion", str(root), "--repo", str(REPO), "--json"])
                self.assertEqual(code, 0, buf.getvalue())
                peaks[ease] = json.loads(buf.getvalue())["motion"]["scenes"][0]["max_speed_px_s"]
        self.assertGreater(peaks["in_quint"], peaks["linear"] * 1.5)


if __name__ == "__main__":
    unittest.main()
