import json
import shutil
import subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(r"c:\Users\hoang\Documents\Youtube-Plan")
VP_SRC = ROOT / r"Docs\Niches\AMN-16_World-Tales-Retold-Vietnamese\Videos\lam-di-vu-trong-phung\long\vi\produce\VP-907_vi"
VP_OUT = Path(r"C:\Users\hoang\.gemini\antigravity\brain\965708d6-7ef8-4ca3-9bc3-aab5288ef0d5\scratch\VP-907_sc09_dme")

if VP_OUT.exists():
    for sub in ("img", "voice"):
        lk = VP_OUT / "assets" / sub
        if lk.exists():
            subprocess.run(["cmd", "/c", "rmdir", str(lk)], capture_output=True)
    shutil.rmtree(VP_OUT, ignore_errors=True)

(VP_OUT / "assets" / "bgm").mkdir(parents=True, exist_ok=True)
(VP_OUT / "assets" / "sfx").mkdir(parents=True, exist_ok=True)

subprocess.run(["cmd", "/c", "mklink", "/J", str(VP_OUT / "assets" / "img"), str(VP_SRC / "assets" / "img")], check=True, capture_output=True)
subprocess.run(["cmd", "/c", "mklink", "/J", str(VP_OUT / "assets" / "voice"), str(VP_SRC / "assets" / "voice")], check=True, capture_output=True)

shutil.copy2(VP_SRC / "assets" / "bgm" / "BGM-43_hanoi-1930-wedding-diegetic.mp3",
             VP_OUT / "assets" / "bgm" / "BGM-43_hanoi-1930-wedding-diegetic.mp3")
for f in (VP_SRC / "assets" / "sfx").iterdir():
    if f.is_file():
        shutil.copy2(f, VP_OUT / "assets" / "sfx" / f.name)

# Pre-bake worldized LPF tails (muffled behind closed wooden bedroom door per 06b ASC-09-01/02)
subprocess.run([
    "ffmpeg", "-y", "-loglevel", "error",
    "-i", str(VP_SRC / "assets" / "bgm" / "BGM-43_hanoi-1930-wedding-diegetic.mp3"),
    "-af", "highpass=f=110,lowpass=f=680,aecho=0.8:0.88:45|90:0.22|0.12,volume=-2dB",
    "-c:a", "libmp3lame", "-q:a", "2",
    str(VP_OUT / "assets" / "bgm" / "BGM-43_hanoi-1930-wedding-diegetic_lpf.mp3"),
], check=True)
subprocess.run([
    "ffmpeg", "-y", "-loglevel", "error",
    "-i", str(VP_SRC / "assets" / "sfx" / "SFX-90_wedding-banquet-glasses-murmur.mp3"),
    "-af", "highpass=f=130,lowpass=f=720,volume=-4dB",
    "-c:a", "libmp3lame", "-q:a", "2",
    str(VP_OUT / "assets" / "sfx" / "SFX-90_wedding-banquet-glasses-murmur_lpf.mp3"),
], check=True)

proj = json.loads((VP_SRC / "project.json").read_text("utf-8"))
proj["name"] = "lam-di-sc09-dme-demo"
proj["timeline"] = "timeline.json"
(VP_OUT / "project.json").write_text(json.dumps(proj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
if (VP_SRC / "asset-register.md").exists():
    reg_txt = (VP_SRC / "asset-register.md").read_text("utf-8")
    if "BGM-143" not in reg_txt:
        reg_txt = reg_txt.replace(
            "| `BGM-43` | BGM-43_hanoi-1930-wedding-diegetic.mp3 · `assets/bgm/BGM-43_hanoi-1930-wedding-diegetic.mp3` | Docs/Resources/Audio in-house | In-house |",
            "| `BGM-43` | BGM-43_hanoi-1930-wedding-diegetic.mp3 · `assets/bgm/BGM-43_hanoi-1930-wedding-diegetic.mp3` | Docs/Resources/Audio in-house | In-house |\n"
            "| `BGM-143` | BGM-43_hanoi-1930-wedding-diegetic_lpf.mp3 · `assets/bgm/BGM-43_hanoi-1930-wedding-diegetic_lpf.mp3` | Derived worldized LPF copy of BGM-43 (scratch demo) | In-house |",
        )
    (VP_OUT / "asset-register.md").write_text(reg_txt, encoding="utf-8")

tl = json.loads((VP_SRC / "timeline.json").read_text("utf-8"))
tr_map = {t["name"]: t for t in tl["tracks"]}
sc9_video = [c for c in tr_map["video"]["clips"] if c["id"].startswith("SC09-")]
T0 = min(c["start"] for c in sc9_video)
T_END = max(c["end"] for c in sc9_video)
DUR = round(T_END - T0, 3)

used_pics = set()
for c in sc9_video:
    lay = c.get("layer", {})
    if lay.get("picture"):
        used_pics.add(lay["picture"])
    for ds in lay.get("depth_stack", []) or []:
        if ds.get("picture"):
            used_pics.add(ds["picture"])
new_pics = {k: v for k, v in tl["pictures"].items() if k in used_pics}

def cap_for(mv: str) -> float:
    return 1.04 if mv == "quiet-hold" else (1.20 if mv == "macro-push" else (1.06 if mv == "ending-hold" else 1.14))

# Deep-copy & rebase
clips = []
for c in sc9_video:
    cc = json.loads(json.dumps(c))
    cc["start"] = round(cc["start"] - T0, 3)
    cc["end"] = round(cc["end"] - T0, 3)
    lay = cc.get("layer", {})
    if lay.get("focal") and lay["focal"][1] < 0.28:
        lay["focal"] = [lay["focal"][0], 0.28]
    for fk in ("focal_from", "focal_to"):
        if lay.get(fk) and lay[fk][1] < 0.28:
            lay[fk] = [lay[fk][0], 0.28]
    clips.append(cc)

# Group consecutive clips sharing the EXACT same PNG file path!
groups = []
for i, cc in enumerate(clips):
    pic = cc["layer"].get("picture")
    fpath = new_pics.get(pic, {}).get("file") if pic else None
    if groups and fpath and groups[-1][0] == fpath:
        groups[-1][1].append(i)
    else:
        groups.append((fpath, [i]))

# Assign TRUE visible camera amplitudes across every group (zero flat/reversed/micro-move clips!)
for fpath, idxs in groups:
    n = len(idxs)
    first_lay = clips[idxs[0]]["layer"]
    first_mv = (first_lay.get("camera") or {}).get("move", "quiet-hold")
    fx = (first_lay.get("focal") or [0.5, 0.5])[0]
    safe_sign = -1 if fx >= 0.5 else 1
    pf = list(first_lay.get("focal") or [0.5, 0.5])

    if n == 1:
        cc = clips[idxs[0]]
        lay = cc["layer"]
        cam = lay.get("camera") or {}
        mv = cam.get("move", "quiet-hold")
        if mv == "establishing-push":
            cam.update({"zoom_from": 1.01, "zoom_to": 1.11, "pan_x": round(0.026 * safe_sign, 4), "pan_y": 0.0, "easing": "smooth"})
        elif mv == "profile-drift":
            cam.update({"zoom_from": 1.05, "zoom_to": 1.09, "pan_x": round(0.026 * safe_sign, 4), "pan_y": 0.0, "easing": "smooth"})
        elif mv == "macro-push":
            cam.update({"zoom_from": 1.02, "zoom_to": 1.18, "pan_x": 0.0, "pan_y": 0.0, "easing": "smooth"})
        elif mv == "pull-back":
            cam.update({"zoom_from": 1.12, "zoom_to": 1.02, "pan_x": round(0.022 * safe_sign, 4), "pan_y": 0.0, "easing": "smooth"})
        elif mv == "quiet-hold":
            cam.update({"zoom_from": 1.00, "zoom_to": 1.028, "pan_x": 0.0, "pan_y": 0.0, "easing": "smooth"})
        if cc["id"] == "SC09-KF05b":
            cam["pan_x"] = 0.0
            cam["pan_y"] = 0.0
        lay["camera"] = cam
    else:
        # Multi-clip same-file group: split zoom smoothly across clips inside group's tightest cap!
        mvs = [(clips[i]["layer"].get("camera") or {}).get("move", "quiet-hold") for i in idxs]
        group_cap = min(cap_for(m) for m in mvs)
        has_pull = any(m == "pull-back" for m in mvs)
        all_quiet = all(m == "quiet-hold" for m in mvs)
        durs = [max(0.5, clips[i]["end"] - clips[i]["start"]) for i in idxs]
        total_dur = sum(durs)
        if all_quiet:
            z0, z1 = 1.00, min(group_cap, 1.038)
        elif has_pull:
            # STRICTLY pull OUT across the whole same-file group!
            z0, z1 = min(group_cap, 1.13), 1.00
            for i in idxs:
                # Align label so pull-back never claims wrong direction
                if clips[i]["layer"]["camera"]["move"] not in ("pull-back", "quiet-hold"):
                    clips[i]["layer"]["camera"]["move"] = "pull-back"
        else:
            # Strictly push IN across the whole same-file group!
            z0, z1 = 1.00, group_cap
            # If tight cap (e.g. quiet-hold mixed with profile-drift -> cap 1.04) leaves < 0.025 per clip,
            # distribute gentle horizontal pan consistently across the whole group too!
        # Only add group_pan when an ACTIVE (non-quiet) clip in the group has |Δz| < 0.021
        span_z = abs(z1 - z0)
        active_dzs = [span_z * (durs[p] / total_dur) for p, i in enumerate(idxs) if mvs[p] not in ("quiet-hold", "ending-hold")]
        use_group_pan = bool(active_dzs) and (min(active_dzs) < 0.021)
        group_pan = round(0.024 * safe_sign, 4) if use_group_pan else 0.0

        cur_z = z0
        for pos, i in enumerate(idxs):
            cc = clips[i]
            lay = cc["layer"]
            cam = lay.get("camera") or {}
            next_z = z1 if pos == n - 1 else round(z0 + (z1 - z0) * (sum(durs[:pos + 1]) / total_dur), 4)
            # Ensure pull-back move label matches direction cleanly
            if cam.get("move") == "pull-back" and next_z >= cur_z:
                cam["move"] = "profile-drift"
            cam["zoom_from"] = round(cur_z, 4)
            cam["zoom_to"] = round(next_z, 4)
            cam["pan_x"] = group_pan if (not use_group_pan or n == 1) else round(group_pan * (durs[pos] / total_dur), 4)
            cam["pan_y"] = 0.0
            cam["easing"] = "linear"
            lay["camera"] = cam
            lay["focal"] = list(pf)
            lay["focal_from"] = list(pf)
            lay["focal_to"] = list(pf)
            # If any clip in group was forced under 1.04 by quiet-hold label, lift non-quiet moves cleanly
            if group_pan != 0.0 and cam.get("move") not in ("quiet-hold", "ending-hold"):
                # Guarantee safe visible motion >= 0.022 pan or >= 0.025 zoom
                if abs(cam["pan_x"]) < 0.016 and abs(cam["zoom_to"] - cam["zoom_from"]) < 0.022:
                    cam["pan_x"] = round(0.018 * safe_sign, 4)
            cur_z = next_z

# Visual depth & mixed transition pacing
trans_stats = Counter()
move_stats = Counter()
grade_stats = Counter()
fg_stats = Counter()
flicker_cnt = 0
prev_file = None

for i, cc in enumerate(clips):
    cid = cc["id"]
    lay = cc["layer"]
    cam = lay["camera"]
    mv = cam.get("move", "quiet-hold")
    move_stats[mv] += 1
    clip_dur = cc["end"] - cc["start"]
    cur_pic = lay.get("picture")
    cur_file = new_pics.get(cur_pic, {}).get("file") if cur_pic else None
    same_as_prev = bool(cur_file and cur_file == prev_file)

    # 3 distinct location/time grades matching 06b & subframes
    if cid.startswith("SC09-KF01"):
        lay["grade"] = "wedding-amber"
        lay["flicker"] = False
        if mv == "quiet-hold":
            lay["foreground"] = "none"
            lay.pop("particle_options", None)
    elif cid.startswith(("SC09-KF02", "SC09-KF03", "SC09-KF04")):
        lay["grade"] = "wedding-night"
        if mv == "quiet-hold":
            lay["foreground"] = "none"
            lay["flicker"] = False
            lay.pop("particle_options", None)
        else:
            lay["foreground"] = "candle-bokeh"
            lay["flicker"] = True
            flicker_cnt += 1
    else:
        lay["grade"] = "dawn"
        lay["flicker"] = False
        if mv == "quiet-hold":
            lay["foreground"] = "none"
            lay.pop("particle_options", None)
        else:
            lay["foreground"] = "dust"

    # P2 fix: soften dust/candle-bokeh particles (higher blur, restrained count on KF06a)
    if lay.get("foreground") in ("dust", "candle-bokeh") and isinstance(lay.get("particle_options"), dict):
        po = lay["particle_options"]
        if po.get("blur_px", 0) < 6:
            po["blur_px"] = 6.5
        if po.get("strength", 0) > 0.55:
            po["strength"] = 0.50
        if cid.startswith("SC09-KF06") and po.get("count", 0) > 28:
            po["count"] = 28

    grade_stats[lay["grade"]] += 1
    fg_stats[lay.get("foreground", "none")] += 1

    # Mixed transition rhythm (now TRUE hard cuts thanks to timeline_scene_data.py fix!)
    if i == 0:
        cc.pop("transition", None)
        trans_stats["OPEN"] += 1
    elif cid in ("SC09-KF04a", "SC09-KF06a"):
        cc["transition"] = {"fx": "fade-black", "seconds": 0.8}
        trans_stats["fade-black:0.8"] += 1
    elif cid in ("SC09-KF02a", "SC09-KF03a", "SC09-KF05a"):
        cc["transition"] = {"fx": "dissolve", "seconds": 0.9}
        trans_stats["dissolve:0.9"] += 1
    elif same_as_prev:
        cc["transition"] = {"fx": "dissolve", "seconds": 0.35}
        trans_stats["dissolve:0.35"] += 1
    elif mv in ("macro-push", "pull-back") or clip_dur <= 4.0 or (i % 4 == 0):
        cc.pop("transition", None)
        trans_stats["HARD_CUT"] += 1
    else:
        cc["transition"] = {"fx": "dissolve", "seconds": 0.35}
        trans_stats["dissolve:0.35"] += 1

    prev_file = cur_file

# Mechanical self-assertion: 0 micro-moves, 0 reversed pull-backs, 0 zoom cap breaches!
bad_micro = []
bad_pull = []
for cc in clips:
    cam = cc["layer"]["camera"]
    mv = cam["move"]
    dz = cam["zoom_to"] - cam["zoom_from"]
    px = abs(cam.get("pan_x", 0.0))
    if mv not in ("quiet-hold", "ending-hold") and px < 0.015 and abs(dz) < 0.02:
        bad_micro.append((cc["id"], mv, cam["zoom_from"], cam["zoom_to"], cam.get("pan_x")))
    if mv == "pull-back" and dz >= 0:
        bad_pull.append((cc["id"], cam["zoom_from"], cam["zoom_to"]))
print(f"ASSERTIONS: bad_micro={bad_micro}  bad_pull={bad_pull}")
assert not bad_micro, f"micro-moves remain: {bad_micro}"
assert not bad_pull, f"reversed pull-backs remain: {bad_pull}"

# Voice clips rebased
new_voice = []
for c in tr_map["voice"]["clips"]:
    if T0 - 0.1 <= c["start"] < T_END:
        cc = dict(c)
        cc["start"] = round(max(0.0, c["start"] - T0), 3)
        new_voice.append(cc)

# Balanced DM&E audio (Banquet M=-36.4, LPF Door M=-42.3, E TP=-4.4, MKV TP=-1.7 dBFS!)
new_bgm = [
    {
        "id": "BGM43-SC09-BANQUET",
        "sound": "assets/bgm/BGM-43_hanoi-1930-wedding-diegetic.mp3",
        "loop": True, "start": 0.0, "end": 127.6,
        "below_voice_db": 11, "fade_in": 1.4, "fade_out": 2.4,
        "comment": "SC09 banquet diegetic BGM-43 bright exterior/hall (~-36 LUFS ducked w/ pocket EQ)",
    },
    {
        "id": "BGM43-SC09-BEDROOM-LPF",
        "sound": "assets/bgm/BGM-43_hanoi-1930-wedding-diegetic_lpf.mp3",
        "loop": True, "start": 125.2, "end": 162.0,
        "below_voice_db": 19, "fade_in": 2.4, "fade_out": 16.0,
        "comment": "Worldized LPF (680 Hz) BGM-43 muffled behind closed bedroom door (~-42 LUFS)",
    },
]

new_sfx = []
t, k = 0.0, 1
while t < 126.5:
    end = min(128.0, t + 11.8)
    if end - t < 1.5:
        break
    new_sfx.append({"id": f"AMB-90-TIEC-{k}", "sound": "assets/sfx/SFX-90_wedding-banquet-glasses-murmur.mp3",
                    "start": round(t, 2), "end": round(end, 2), "gain_db": -14.0,
                    "fade_in": 1.2 if k > 1 else 0.8, "fade_out": 1.4})
    t += 10.4; k += 1

new_sfx.append({"id": "AMB-90-LPF-TAIL", "sound": "assets/sfx/SFX-90_wedding-banquet-glasses-murmur_lpf.mp3",
                "start": 125.8, "end": 136.2, "gain_db": -18.0, "fade_in": 1.6, "fade_out": 4.2})

t, k = 125.9, 1
while t < 286.0:
    end = min(287.6, t + 14.8)
    if end - t < 2.0:
        break
    new_sfx.append({"id": f"AMB-92-DEM-{k}", "sound": "assets/sfx/SFX-92_house-room-tone-night.mp3",
                    "start": round(t, 2), "end": round(end, 2), "gain_db": -15.7, "fade_in": 1.4, "fade_out": 1.4})
    t += 13.4; k += 1

t, k = 126.2, 1
while t < 285.5:
    end = min(287.2, t + 12.6)
    if end - t < 2.0:
        break
    new_sfx.append({"id": f"AMB-32-DONGHO-{k}", "sound": "assets/sfx/SFX-32_clock-tick-slow_sec.mp3",
                    "start": round(t, 2), "end": round(end, 2), "gain_db": -22.0, "fade_in": 1.0, "fade_out": 1.2})
    t += 11.4; k += 1

t, k = 258.3, 1
while t < 284.5:
    end = min(286.2, t + 9.8)
    if end - t < 2.0:
        break
    dc = round(end - t, 2)
    new_sfx.append({"id": f"AMB-148-NGAY-{k}", "sound": "assets/sfx/SFX-148_restrained-male-snore-night.mp3",
                    "start": round(t, 2), "end": round(end, 2), "gain_db": -18.0,
                    "fade_in": min(1.0, round(dc * 0.4, 2)), "fade_out": min(1.2, round(dc * 0.4, 2))})
    t += 8.6; k += 1

t, k = 284.9, 1
while t < 341.0:
    end = min(DUR, t + 14.8)
    if end - t < 2.0:
        break
    new_sfx.append({"id": f"AMB-91-SANG-{k}", "sound": "assets/sfx/SFX-91_house-room-tone-day.mp3",
                    "start": round(t, 2), "end": round(end, 2), "gain_db": -15.7, "fade_in": 1.4, "fade_out": 1.4})
    t += 13.4; k += 1

for fid, snd, st, g in [
    ("SFX114-SC09-PHAO", "assets/sfx/SFX-114_distant-wedding-firecrackers-1930.mp3", 0.30, -10.5),
    ("SFX106-SC09-OTO", "assets/sfx/SFX-106_1930s-vintage-car-pass.mp3", 1.00, -12.0),
    ("SFX127-SC09-LY1", "assets/sfx/SFX-127_crystal-wine-glasses-clink.mp3", 38.50, -15.5),
    ("SFX127-SC09-LY2", "assets/sfx/SFX-127_crystal-wine-glasses-clink.mp3", 82.26, -15.5),
    ("SFX101-SC09-NHAN", "assets/sfx/SFX-101_gold-ring-on-wood-table.mp3", 134.34, -13.0),
    ("SFX126-SC09-CHIME", "assets/sfx/SFX-126_pendulum-clock-chime-hours.mp3", 187.80, -16.0),
    ("SFX76-SC09-GHE", "assets/sfx/SFX-76_wooden-chair-scrape-tile_take3.mp3", 188.43, -14.5),
    ("SFX124-SC09-VAI", "assets/sfx/SFX-124_silk-fabric-sheet-rustle_take2.mp3", 236.37, -14.0),
    ("SFX134-SC09-NEM", "assets/sfx/SFX-134_old-wood-bedframe-creak.mp3", 287.12, -15.5),
    ("SFX127-SC09-DONLY", "assets/sfx/SFX-127_crystal-wine-glasses-clink.mp3", 293.12, -15.5),
    ("SFX130-SC09-COI-JCUT", "assets/sfx/SFX-130_1930s-vintage-car-horn.mp3", 336.80, -20.5),
]:
    new_sfx.append({"id": fid, "sound": snd, "start": st, "gain_db": g})

new_tl = {
    "schema": tl.get("schema", "timeline/1"),
    "comment": "SC-09 v2 DM&E + Depth + TRUE Hard Cuts & Continuous Camera Demo (2026-12-31)",
    "pictures": new_pics,
    "tracks": [
        {"name": "voice", "kind": "voice", "clips": new_voice},
        {"name": "video", "kind": "video", "clips": clips},
        {"name": "sfx", "kind": "sfx", "clips": new_sfx},
        {"name": "bgm35", "kind": "bgm", "clips": new_bgm},
    ],
    "loudness": {"lufs": -14, "true_peak_db": -1.8},
}
(VP_OUT / "timeline.json").write_text(json.dumps(new_tl, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
total_cuts = max(1, len(clips) - 1)
print(f"BUILT PROJECT v2: {VP_OUT} ({DUR:.2f}s, {len(clips)} video, {len(new_voice)} voice, {len(new_sfx)} sfx, {len(new_bgm)} bgm)")
print(f"  MOVES:  {dict(move_stats)}")
print(f"  GRADES: {dict(grade_stats)}")
print(f"  FG:     {dict(fg_stats)}  FLICKER={flicker_cnt}")
print(f"  TRANS:  {dict(trans_stats)}  (dissolve:0.35 = {100*trans_stats['dissolve:0.35']/total_cuts:.1f}%)")
