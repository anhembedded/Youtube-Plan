#!/usr/bin/env python3
"""Check the codes a storyboard names against the stock (write-storyboard, step 3 "Inventory").

Reads `06_VISUAL_STORYBOARD.md` and `06b_AUDIO_DESIGN.md` of one format and language and looks up every code:
  SFX-nn, BGM-nn, OUTRO-nn  in Docs/Resources/Audio/{SFX,BGM,Outro}/ (a file named like the code)
  FX-nn                     in the effect catalogue tools/vidkit/docs/fx/README.md (a table row, state "đã cài")

A code that is not in the stock is an error unless its line says it is new (Required, mới, cần tạo, tạo mới, Asset Spec).
It checks that a code exists, not that it fits the shot; a person decides that.

Usage: check_stock.py <video folder> [--format long|short] [--lang en|vi]     exit 1 when a code is missing and not declared new
Standard library only.
"""
import argparse, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
AUDIO = {"SFX": ROOT / "Docs/Resources/Audio/SFX", "BGM": ROOT / "Docs/Resources/Audio/BGM", "OUTRO": ROOT / "Docs/Resources/Audio/Outro"}
CATALOGUE = ROOT / "tools/vidkit/docs/fx/README.md"
CODE = re.compile(r"\b(SFX|BGM|OUTRO|FX)-(\d+)\b")
NEW = re.compile(r"required|mới|cần tạo|tạo mới|asset spec|to create|new|tech-request", re.I)


def catalogue_fx():
    """Codes of the catalogue and whether each is installed."""
    found = {}
    if CATALOGUE.exists():
        for line in CATALOGUE.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^\|\s*(FX-\d+)\s*\|", line)
            if m:
                found[m.group(1)] = "đã cài" in line
    return found


def stock_file(kind, code):
    d = AUDIO[kind]
    return d.exists() and any(p.name.startswith(code + "_") or p.name == code for p in d.iterdir())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--format", default="long")
    ap.add_argument("--lang", default="en")
    a = ap.parse_args()
    v = Path(a.video).resolve()
    folder = v / a.format / a.lang
    if not (folder / "06_VISUAL_STORYBOARD.md").exists():
        folder = v / a.format
    files = [f for f in (folder / "06_VISUAL_STORYBOARD.md", folder / "06b_AUDIO_DESIGN.md") if f.exists()]
    if not files:
        sys.exit("no 06_VISUAL_STORYBOARD.md or 06b_AUDIO_DESIGN.md under " + str(folder))
    fx = catalogue_fx()
    rows, bad = {}, 0
    for f in files:
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for kind, num in CODE.findall(line):
                code = f"{kind}-{num}"
                if kind == "FX":
                    state = "in stock" if fx.get(code) else ("in catalogue, not installed" if code in fx else "missing")
                else:
                    state = "in stock" if stock_file(kind, code) else "missing"
                declared = bool(NEW.search(line))
                if state != "in stock":
                    state = state + (" (declared new)" if declared else " (UNDECLARED)")
                    bad += 0 if declared else 1
                rows.setdefault(code, []).append((f.name, n, state))
    print("| Code | State | Where |\n| :--- | :--- | :--- |")
    for code in sorted(rows, key=lambda c: (c.split("-")[0], int(c.split("-")[1]))):
        states = sorted({s for _, _, s in rows[code]})
        where = ", ".join(f"{fn}:{ln}" for fn, ln, _ in rows[code][:4]) + (" ..." if len(rows[code]) > 4 else "")
        print(f"| {code} | {'; '.join(states)} | {where} |")
    print(f"\n{len(rows)} codes, {bad} missing and not declared new")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
