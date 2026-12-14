"""Integration: the niche pack's `looks`, `easings` and `defaults` reach a timeline project through `video-frame --info` (VK-177, review of 2026-12-14)."""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from vidkit.project.impl.cli import main

from ._vk_project_fixture import write_project
from .test_vk128_parenting_integration import _scenes

PACK = {"schema": 1,
        "looks": {"warm": {"tint": [255, 170, 80], "tint_amount": 0.25}},
        "easings": {"snap": "bezier(0.2,0,0,1)"},
        "defaults": {"fx": {"micro-push": {"dz": 0.08}}}}
LAYERS = [{"fx": "adjust", "look": "warm"},
          {"fx": "FX-01", "picture": "VA-01", "keys": [{"t": 0.0, "x": 0.0, "ease": "snap"}, {"t": 0.9, "x": 50.0}]},
          {"fx": "micro-push", "picture": "VA-01"}]


def _info(pack: dict | None, layers: list[dict]) -> tuple[int, str, str]:
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        niche = repo / "Docs/Niches/AMN-13"
        niche.mkdir(parents=True)
        (niche / "pack.json").write_text(json.dumps(pack or {"schema": 1}), encoding="utf-8")
        project = write_project(repo / "VP-999_pack", _scenes(layers))
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(["video-frame", str(project), "--repo", str(repo), "--at", "0.5", "--info", "--no-image", "--json"])
        return code, out.getvalue(), err.getvalue()


class TestVk177PackTablesIntegration(unittest.TestCase):
    def test_regression_a_timeline_uses_the_pack_look_ease_and_default(self):
        """Review of 2026-12-14, VK-177: with the tables in the niche `pack.json`, `look: warm`, `ease: snap` and a `micro-push` that leaves `dz` out all build; the info shows the curve of the pack."""
        code, out, err = _info(PACK, LAYERS)
        self.assertEqual(code, 0, out + err)
        layers = [lay for lay in json.loads(out)["frames"][0]["layers"] if lay["kind"] != "source_line"]
        details = [lay.get("detail") or "" for lay in layers]
        self.assertTrue(any(d.startswith("ease CubicBezierEasing") for d in details), details)
        self.assertNotIn("unknown look", out + err)

    def test_vk177_without_the_tables_the_look_is_refused_naming_the_pack(self):
        """VK-177: a pack without `looks` still refuses `look: warm`, and the fix says to define it in the niche `pack.json`."""
        code, out, err = _info(None, LAYERS[:1])
        self.assertNotEqual(code, 0)
        self.assertIn("unknown look 'warm'", out + err)
        self.assertIn("pack.json", out + err)


if __name__ == "__main__":
    unittest.main()
