#!/usr/bin/env python3
"""Build VP-905 full-film UI timeline from VP-903 (audio/575 beats) + VP-904 (UI pilot).

Layout grammar (locked pilot): paper background, ink-bordered panel rotating
full / left / right / skew, establishing beat of each scene = large full panel,
enter slide+scale, FX-13 wipe on scene change, FX-11 crossfade inside scene,
cinematic zoom keys preserved from VP-903.
Anti-blank rule (owner bug 2026-12-23): first frame carries title+art;
transitions overlap previous art, paper-only exposure must stay <= 0.3s.
"""
import json, copy, os, re

ROOT = os.path.expanduser("~/workspace/your_files/amn16-lam-di")
base = json.load(open(f"{ROOT}/full-film/VP-903_vi/timeline.json"))
pilot = json.load(open(f"{ROOT}/pilot-ui/VP-904_vi/timeline.json"))

LAYOUTS = {
    "full":  ([[0.045,0.055],[0.965,0.055],[0.965,0.895],[0.045,0.895]], [0,0.055]),
    "left":  ([[0.045,0.075],[0.755,0.075],[0.755,0.895],[0.045,0.895]], [-0.05,0.02]),
    "right": ([[0.285,0.075],[0.965,0.075],[0.965,0.895],[0.285,0.895]], [0.05,0.02]),
    "skew":  ([[0.06,0.085],[0.95,0.05],[0.965,0.885],[0.045,0.92]],    [0,0.055]),
}
CYCLE = ["left", "right", "skew", "full", "right", "left", "full", "skew"]
# big chapters: first scene -> (chapter plate id, quote plate id)
CHAPTERS = {8: ("UI-912","UI-913"), 22: ("UI-914","UI-915"), 34: ("UI-916","UI-917"),
            44: ("UI-918","UI-919"), 55: ("UI-920","UI-921")}
NEW_PICS = {
    "UI-912": "assets/ui/chapter-big-2.png", "UI-913": "assets/ui/quote-2.png",
    "UI-914": "assets/ui/chapter-big-3.png", "UI-915": "assets/ui/quote-3.png",
    "UI-916": "assets/ui/chapter-big-4.png", "UI-917": "assets/ui/quote-4.png",
    "UI-918": "assets/ui/chapter-big-5.png", "UI-919": "assets/ui/quote-5.png",
    "UI-920": "assets/ui/chapter-big-6.png", "UI-921": "assets/ui/quote-6.png",
}

def panel_layer(picture, layout, keys, focal):
    poly, off = LAYOUTS[layout]
    return {"fx":"comic-panel","kind":"inset","picture":picture,"polygon":poly,
            "placement":"panel","border_width_ratio":0.0035,"border_colour":[38,30,26],
            "focal":focal,"zoom":1.0,"enter_seconds":0.55,"keys":keys,
            "gutter_colour":[243,234,214],"enter_offset":off,"enter_scale":0.965}

def main():
    pics = dict(base["pictures"])
    for k, v in pilot["pictures"].items():
        if k.startswith("UI-"): pics[k] = v
    for k, v in NEW_PICS.items(): pics[k] = {"file": v}

    tracks = {t["name"]: t for t in base["tracks"]}
    pilot_video = {c["id"]: c for c in next(t for t in pilot["tracks"] if t["name"]=="video")["clips"]}
    pilot_overlay = next(t for t in pilot["tracks"] if t["name"]=="overlay")["clips"]

    video, overlays = [], list(pilot_overlay)
    # anti-blank: title must be visible on frame 0
    for o in overlays:
        if o["id"] == "UI-TITLE": o["start"] = 0.0

    prev_scene = None
    for clip in tracks["video"]["clips"]:
        m = re.match(r"SC(\d+)-B(\d+)", clip["id"]); scene, beat = int(m.group(1)), int(m.group(2))
        if clip["id"] in pilot_video:  # SC01-07 keep approved pilot layout verbatim
            video.append(copy.deepcopy(pilot_video[clip["id"]]))
            prev_scene = scene; continue
        src = clip["layer"]; keys = src.get("keys", [])
        if beat == 1: layout = "full"                      # establishing large
        elif scene in CHAPTERS and beat == 2: layout = "left"  # quote column right
        else: layout = CYCLE[(beat - 2) % len(CYCLE)]
        new = {"id": clip["id"], "start": clip["start"], "end": clip["end"], "source": "backdrop",
               "layer": {"fx": "group", "layers": [
                   {"fx":"comic-panel","kind":"inset","picture":"UI-901",
                    "polygon":[[0,0],[1,0],[1,1],[0,1]],"placement":"panel",
                    "border_width_ratio":0,"enter_seconds":0.01},
                   panel_layer(src["picture"], layout, keys, src.get("focal",[0.5,0.5]))]}}
        if prev_scene is not None:
            new["transition"] = ({"fx":"FX-13","seconds":0.55} if scene != prev_scene
                                 else {"fx":"FX-11","seconds":0.35})
        video.append(new)
        if scene in CHAPTERS and beat == 1:
            ch, _ = CHAPTERS[scene]
            overlays.append({"id": f"UI-CHAPTER-SC{scene:02d}", "start": round(clip["start"]+0.15,3),
                "end": round(clip["end"]-0.05,3), "source": "backdrop",
                "layer": {"fx":"comic-panel","kind":"inset","picture":ch,
                          "polygon":[[0,0],[1,0],[1,1],[0,1]],"placement":"panel",
                          "border_width_ratio":0,"enter_seconds":0.6,
                          "enter_offset":[0,-0.015],"enter_scale":0.98}})
        if scene in CHAPTERS and beat == 2:
            _, q = CHAPTERS[scene]
            overlays.append({"id": f"UI-QUOTE-SC{scene:02d}", "start": round(clip["start"]+0.15,3),
                "end": round(clip["end"]-0.05,3), "source": "backdrop",
                "layer": {"fx":"comic-panel","kind":"inset","picture":q,
                          "polygon":[[0,0],[1,0],[1,1],[0,1]],"placement":"panel",
                          "border_width_ratio":0,"enter_seconds":0.6,
                          "enter_offset":[-0.02,0],"enter_scale":0.98}})
        prev_scene = scene

    for o in overlays:
        off = o["layer"].get("enter_offset", [0, 0])
        o["layer"]["enter_offset"] = [min(off[0], 0.0) if off[0] > 0 else off[0],
                                      max(off[1], -0.015)]
    overlays.sort(key=lambda o: o["start"])
    out = {"schema": "timeline/1",
           "comment": ("VP-905 full-film UI giay kem/muc/do den: 575 beat SC01-64 tren nen VP-903 "
                       "(voice ffd644d, BGM/SFX 06b), layout VP-904 nhan toan phim, the chuong lon "
                       "SC08/22/34/44/55 + quote plate. Anti-blank: frame 0 co title+tranh, "
                       "transition overlap tranh cu, khong ho giay trong >0.3s."),
           "pictures": pics,
           "tracks": [tracks["voice"],
                      {"name":"video","kind":"video","clips":video},
                      {"name":"overlay","kind":"overlay","clips":overlays},
                      tracks["sfx"], tracks["bgm"]]}
    dst = f"{ROOT}/full-ui/VP-905_vi/timeline.json"
    json.dump(out, open(dst, "w"), ensure_ascii=False, indent=1)
    print(dst, "video", len(video), "overlay", len(overlays), "pics", len(pics),
          "dur", video[-1]["end"])

if __name__ == "__main__":
    main()
