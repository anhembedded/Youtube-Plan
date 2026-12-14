"""A tiny one-picture video project written to a temporary folder, shared by the integration tests of EPIC-036."""
import json
import math
import struct
import wave
from pathlib import Path

from PIL import Image


VOICE = "VA-02_voice.wav"


def write_voice(root: Path, seconds: float = 1, hz: int = 440) -> None:
    """Write the one spoken line of a fixture project (a tone), which the register of the project names."""
    with wave.open(str(root / VOICE), "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(16000)
        wf.writeframes(b"".join(struct.pack("<h", int(8000 * math.sin(2 * math.pi * hz * i / 16000))) for i in range(int(16000 * seconds))))


def write_project(root: Path, scenes: dict, seconds: int = 1, assets: dict[str, str] | None = None) -> Path:
    """Write a minimal timeline project into `root` and return the folder: one picture clip of `seconds`, each layer of the scenes (`{"scenes": [{"layers": [...]}]}`) as an
    overlay clip over the whole scene, and one spoken line. A scene with `"base": False` has no picture under its layers (a clear background); `assets` is `{id: file}` for
    more files of the project (a film), which the register must name. The old `scenes.json` file no longer exists (D-213); the layers are the same dictionaries."""
    root.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (1920, 1080), (40, 60, 80)).save(root / "VA-01_va01.png")
    write_voice(root, seconds)
    (root / "register.md").write_text("## 7. Asset register\n\n| ID | Asset, file | Source | Licence | Checked |\n| :--- | :--- | :--- | :--- | :--- |\n"
                                      "| VA-01 | A picture: `VA-01_va01.png` | drawn for this test | Public Domain (CC0) | 2026-12-05 |\n"
                                      f"| VA-02 | The spoken line: `{VOICE}` | a synthetic tone | Public Domain (CC0) | 2026-12-05 |\n"
                                      + "".join(f"| {k} | A file: `{v}` | made for this test | Public Domain (CC0) | 2026-12-05 |\n" for k, v in (assets or {}).items()), encoding="utf-8")
    (root / "project.json").write_text(json.dumps({
        "id": "VP-999", "name": "epic036", "niche": "AMN-13", "lang": "en",
        "composition": {"width": 1920, "height": 1080, "fps": 10},
        "inputs": {"timeline": "timeline.json", "register": "register.md", "images": ".", "sounds": "."},
        "output": "out.mkv"}), encoding="utf-8")
    video, overlays, start = [], [], 0.0
    for k, scene in enumerate(scenes.get("scenes", []) or [{"layers": []}]):
        base = {"picture": "VA-01"} if scene.get("base", True) else {"layer": {"fx": "null"}}
        video.append({"id": f"{k + 1}", **base, "start": start, "duration": float(seconds), "source": scene.get("source", "Test")})
        overlays += [{"id": f"O{k + 1}_{n}", "start": start, "duration": float(seconds), "layer": layer} for n, layer in enumerate(scene.get("layers", []), 1)]
        start += seconds
    tracks = [{"name": "video", "kind": "video", "clips": video}] + [{"name": f"over{n}", "kind": "overlay", "clips": [clip]} for n, clip in enumerate(overlays, 1)]
    tracks.append({"name": "voice", "kind": "voice", "clips": [{"id": "L1", "audio": VOICE, "text": "Hello.", "start": 0}]})
    extra = {k: v for k, v in scenes.items() if k not in ("scenes",)}
    (root / "timeline.json").write_text(json.dumps({"schema": "timeline/1", "pictures": {"VA-01": {"file": "VA-01_va01.png"}}, **extra, "tracks": tracks}), encoding="utf-8")
    return root
