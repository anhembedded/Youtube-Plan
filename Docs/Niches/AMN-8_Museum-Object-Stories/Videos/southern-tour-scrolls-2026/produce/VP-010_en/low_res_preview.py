"""Make a throw-away copy of this project at a low resolution (default 1664 x 936, the smallest size at which the museum record card still fits) so a draft renders about four times faster.

Usage (from anywhere): python low_res_preview.py [WIDTH HEIGHT]
It writes the copy to `build/VP-010_low` next to this file (inside the repository, because the manifest step refuses inputs outside it; `build/` is ignored by git, so the project and the registers are not touched) and prints
the command to build it.
"""
import json
import shutil
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
repo = next(p for p in here.parents if (p / ".git").exists())
nums = [a for a in sys.argv[1:] if a.isdigit()]
w, h = (int(nums[0]), int(nums[1])) if len(nums) == 2 else (1664, 936)
out = here / "build" / "VP-010_low"
out.mkdir(parents=True, exist_ok=True)
project = json.loads((here / "project.json").read_text(encoding="utf-8"))
inputs = project["inputs"]
for key, value in list(inputs.items()):
    if isinstance(value, str) and not value.startswith("repo:"):
        inputs[key] = str((here / value).resolve()).replace("\\", "/")
project["composition"]["width"], project["composition"]["height"] = w, h
project["name"] = project["name"] + "-low"
project["output"] = "build"
(out / "project.json").write_text(json.dumps(project, indent=2), encoding="utf-8")
scenes = json.loads((here / "scenes.json").read_text(encoding="utf-8"))
for scene in scenes["scenes"]:    # the museum record card has a floor of text size in pixels: in a small frame it shows fewer lines so that it still fits under the source line
    for layer in scene["layers"]:
        if layer.get("fx") == "FX-21" and h < 1000 and "--trim-card" in sys.argv:
            for key in ("credit", "promise", "subtitle", "eyebrow"):
                layer.pop(key, None)
            layer["fields"] = layer["fields"][:2]
(out / "scenes.json").write_text(json.dumps(scenes, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"made {out} at {w} x {h}")
print(f'build it:  python -m vidkit video-make "{out}" --repo "{repo}" --clips "{here.parent.parent / "en" / "clips" / "long" / "scenes"}" --accept --workers 2 --accel fast')
