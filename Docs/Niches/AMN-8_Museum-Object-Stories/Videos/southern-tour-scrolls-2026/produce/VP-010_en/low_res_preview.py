"""Make a throw-away copy of this project at a low resolution (default 960 x 540) so a draft renders about four times faster.

Usage (from anywhere): python low_res_preview.py [WIDTH HEIGHT]
It writes `VP-010_low` in the temporary folder of the machine (outside the repository, so the project, its manifest and the registers are not touched) and prints
the command to build it.
"""
import json
import shutil
import sys
import tempfile
from pathlib import Path

here = Path(__file__).resolve().parent
repo = next(p for p in here.parents if (p / ".git").exists())
w, h = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) == 3 else (960, 540)
out = Path(tempfile.gettempdir()) / "VP-010_low"
out.mkdir(exist_ok=True)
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
        if layer.get("fx") == "FX-21" and h < 1000:
            for key in ("credit", "promise", "subtitle", "eyebrow"):
                layer.pop(key, None)
            layer["fields"] = layer["fields"][:2]
(out / "scenes.json").write_text(json.dumps(scenes, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"made {out} at {w} x {h}")
print(f'build it:  .\\vidkit video-make "{out}" --repo "{repo}" --accept --workers 2 --accel fast')
