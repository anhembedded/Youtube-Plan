"""A tiny one-picture video project written to a temporary folder, shared by the integration tests of EPIC-036."""
import json
import math
import struct
import wave
from pathlib import Path

from PIL import Image


def write_project(root: Path, scenes: dict, seconds: int = 1) -> Path:
    """Write `scenes.json` content `scenes` into a minimal project folder and return the folder."""
    root.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (1920, 1080), (40, 60, 80)).save(root / "va01.png")
    with wave.open(str(root / "voice.wav"), "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(16000)
        wf.writeframes(b"".join(struct.pack("<h", int(8000 * math.sin(2 * math.pi * 440 * i / 16000))) for i in range(16000 * seconds)))
    (root / "script.md").write_text("# Script\n\n## 2. Scenes\n### SC-1\n- **Lời đọc:** Hello.\n", encoding="utf-8")
    (root / "subs.srt").write_text(f"1\n00:00:00,000 --> 00:00:0{seconds},000\nHello.\n", encoding="utf-8")
    (root / "project.json").write_text(json.dumps({
        "id": "VP-999", "name": "epic036", "niche": "AMN-13", "lang": "en",
        "composition": {"width": 1920, "height": 1080, "fps": 10},
        "inputs": {"script": "script.md", "scenes": "scenes.json", "voice": "voice.wav", "subtitles": "subs.srt", "images": ".", "sounds": "."},
        "output": "out.mkv"}), encoding="utf-8")
    (root / "scenes.json").write_text(json.dumps({"version": 1, "pictures": {"VA-01": "va01.png"}, **scenes}), encoding="utf-8")
    return root
