"""Create three aligned 2.5D fixture sets in an explicitly named folder.

Run: python tools/vidkit/examples/epic054/make_layers.py <output-folder>
Each background is drawn before the subject, so its covered pixels are known.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageDraw


def create_scene(name: str, background: tuple, light: tuple, output: Path) -> dict:
    size = (640, 360)
    bg = Image.new("RGBA", size, background + (255,))
    painter = ImageDraw.Draw(bg)
    painter.rectangle((70, 30, 220, 285), fill=light + (255,))
    painter.rectangle((260, 160, 580, 168), fill=(20, 30, 35, 255))
    subject = Image.new("RGBA", size)
    painter = ImageDraw.Draw(subject)
    painter.ellipse((290, 90, 350, 150), fill=(221, 170, 128, 255))
    painter.polygon(((290, 151), (350, 151), (390, 320), (250, 320)), fill=(65, 70, 90, 255))
    foreground = Image.new("RGBA", size)
    ImageDraw.Draw(foreground).rectangle((0, 0, 32, 359), fill=(30, 21, 26, 220))
    master = Image.alpha_composite(Image.alpha_composite(bg, subject), foreground)
    output.mkdir(parents=True, exist_ok=True)
    layers = {"master": master, "bg": bg, "subject": subject, "fg": foreground,
              "mask": subject.getchannel("A")}
    files = {}
    for role, image in layers.items():
        path = output / f"{name}-{role}.png"
        if path.exists():
            raise FileExistsError(f"refusing to replace {path}")
        image.save(path)
        files[role] = {"file": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
    return {"size": list(size), "method": "drawn background before subject", "files": files}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.output.exists() and any(args.output.iterdir()):
        raise FileExistsError(f"output folder is not empty: {args.output}")
    scenes = (("hook", (51, 34, 47), (210, 140, 70)),
              ("rain", (30, 52, 62), (80, 120, 135)),
              ("wedding", (73, 43, 32), (232, 176, 85)))
    report = {name: create_scene(name, bg, light, args.output) for name, bg, light in scenes}
    (args.output / "layer-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    sheet = Image.new("RGB", (640, 300), (30, 30, 30))
    for row, (name, _, _) in enumerate(scenes):
        for col, role in enumerate(("master", "bg", "subject", "fg")):
            image = Image.open(args.output / f"{name}-{role}.png").convert("RGBA")
            image.thumbnail((160, 90))
            sheet.paste(image, (col * 160, row * 100), image)
    sheet.save(args.output / "layer-sheet.png")


if __name__ == "__main__":
    main()
