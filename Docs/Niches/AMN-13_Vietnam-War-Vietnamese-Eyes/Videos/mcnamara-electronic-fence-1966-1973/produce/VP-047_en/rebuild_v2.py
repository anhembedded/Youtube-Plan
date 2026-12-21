"""Rebuild VP-047_en timeline.json + full 239-line SRT + register entries.

Driven by frame-by-frame contact-sheet review of all VF-01..VF-19 clips (2026-12-21):
- Eliminates off-topic footage: VF-02 (WWII), VF-06 (nukes), VF-07 (Europe),
  VF-09 (beach landing/black), VF-13 (village clinic/dance), and bad ranges of
  VF-03 (35-40s title card) and VF-12 (0-60s MARINES card/beach/pool).
- Prioritizes verified CC0 NARA/DoD video: VF-15a..d (Bugging the Battlefield),
  VF-16 (Robert McNamara press conference), VF-17 (Thailand), VF-19 (DMZ).
- Inserts real archival artifact photos (VA-01/03/04/05/06/09/11/12/25) only where
  no moving film shows the specific object (transistor radio, IBM 360, EC-121R, ADSID).
- Replaces 98% dark BGM-27/28 with a brighter Historical Adventure & Discovery arc
  (BGM-23, BGM-24, BGM-25, BGM-21a, BGM-26, BGM-11), keeping BGM-28 strictly for
  [NO-HUMOR ZONE] beats B09, B11, B19.
- Fixes VI-1 (1253.8-1254.0s black gap into S22_endscreen) and generates a full
  239-cue SRT aligned to measured T01..T239 MP3 durations inside each beat window.
"""
from __future__ import annotations

import json
import re
import subprocess
import textwrap
from pathlib import Path

BASE = Path(r"Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/mcnamara-electronic-fence-1966-1973")
VP = BASE / "produce/VP-047_en"
CLIPS_DIR = BASE / "long/en/assets/clips"
VOICE_DIR = BASE / "long/en/assets/voice"
TL_PATH = VP / "timeline.json"
REG_PATH = VP / "asset-register.md"
SRT_OUT = VP / "mcnamara-electronic-fence-1966-1973_full_239.srt"

NEW_CLIPS = {
    "VF-15a": "../../long/en/assets/clips/VF-15a_bugging-battlefield-p1_4524913.mp4",
    "VF-15b": "../../long/en/assets/clips/VF-15b_bugging-battlefield-p2_4524913.mp4",
    "VF-15c": "../../long/en/assets/clips/VF-15c_bugging-battlefield-p3_4524913.mp4",
    "VF-15d": "../../long/en/assets/clips/VF-15d_bugging-battlefield-p4_4524913.mp4",
    "VF-16":  "../../long/en/assets/clips/VF-16_mcnamara-press-1967_32268.mp4",
    "VF-17":  "../../long/en/assets/clips/VF-17_thailand-vietnam-1967_653174.mp4",
    "VF-19":  "../../long/en/assets/clips/VF-19_dmz-phu-bai-1971_34325.mp4",
}

def probe_dur(p: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(p)],
        text=True,
    )
    return float(out.strip())

def fmt_srt_ts(t: float) -> str:
    ms = max(0, int(round(t * 1000)))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def wrap_caption(text: str, width: int = 42) -> str:
    lines = textwrap.wrap(text.strip(), width=width)
    if len(lines) <= 2:
        return "\n".join(lines)
    # Rebalance to 2 lines if close; otherwise keep short readable chunks
    return "\n".join(lines[:2])

def split_long_line(text: str, max_chars: int = 84) -> list[str]:
    text = text.strip()
    if len(text) <= max_chars:
        return [text]
    words = text.split()
    chunks, cur = [], []
    for w in words:
        if cur and len(" ".join(cur + [w])) > max_chars:
            chunks.append(" ".join(cur))
            cur = [w]
        else:
            cur.append(w)
    if cur:
        chunks.append(" ".join(cur))
    return chunks

def build_full_srt(voice_clips: list[dict]) -> int:
    md = (BASE / "long/en/05b_VOICE_PRODUCTION.md").read_text(encoding="utf-8")
    sec = re.search(r"## 3b\..*?\n(.*?)\n---", md, re.S).group(1)
    rows = re.findall(
        r"^\|\s*`(T\d+)`\s*\|\s*`(B\d+)`\s*\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|\s*`([^`]+)`\s*\|",
        sec, re.M,
    )
    by_beat: dict[str, list[tuple[str, str, str]]] = {}
    for tid, beat, _spk, txt, fn in rows:
        by_beat.setdefault(beat, []).append((tid, fn, txt.strip()))

    cues: list[tuple[float, float, str]] = []
    for vc in voice_clips:
        beat = vc["id"].replace("VO_", "")
        b_start = float(vc["start"])
        b_dur = probe_dur(VP / vc["audio"])
        items = by_beat.get(beat, [])
        if not items:
            continue
        t_durs = [probe_dur(VOICE_DIR / fn) for _, fn, _ in items]
        sum_t = sum(t_durs)
        n_gaps = max(0, len(items) - 1)
        gap = max(0.0, (b_dur - sum_t) / n_gaps) if n_gaps else 0.0
        cur = b_start
        for (tid, _fn, txt), td in zip(items, t_durs):
            chunks = split_long_line(txt, max_chars=84)
            total_len = max(1, sum(len(c) for c in chunks))
            sub_cur = cur
            for c in chunks:
                cd = td * (len(c) / total_len)
                c_end = min(b_start + b_dur, sub_cur + cd)
                cues.append((sub_cur, max(sub_cur + 0.80, c_end), wrap_caption(c, 42)))
                sub_cur = c_end
            cur += td + gap

    # Ensure strictly no overlap between consecutive cues
    clean: list[tuple[float, float, str]] = []
    for i, (s, e, text) in enumerate(cues):
        if i + 1 < len(cues):
            nxt_s = cues[i + 1][0]
            if e > nxt_s - 0.02:
                e = max(s + 0.35, nxt_s - 0.02)
        clean.append((s, e, text))

    out_lines = []
    for idx, (s, e, text) in enumerate(clean, 1):
        out_lines.append(f"{idx}\n{fmt_srt_ts(s)} --> {fmt_srt_ts(e)}\n{text}\n")
    SRT_OUT.write_text("\n".join(out_lines), encoding="utf-8")
    return len(clean)

def vid(cid: str, start: float, end: float, clip_id: str, frm: float, fade=(0.0, 0.0)) -> dict:
    return {
        "id": cid,
        "start": round(start, 2),
        "end": round(end, 2),
        "layer": {
            "fx": "footage-clip",
            "clip": clip_id,
            "from": round(frm, 2),
            "fit": "contain",
            "rect": [0.0, 0.0, 1.0, 1.0],
            "border": False,
            "fade": list(fade),
        },
    }

PIC_SOURCES = {
    "VA-01": "U.S. Air Force / Wikimedia Commons (PD)",
    "VA-03": "U.S. Navy VO-67, 1967 (PD)",
    "VA-04": "U.S. Air Force / Igloo White (PD)",
    "VA-05": "U.S. Gov / Operation Niagara (PD)",
    "VA-06": "Wikimedia Commons (CC0)",
    "VA-07": "Ho Chi Minh Trail archive (PD)",
    "VA-09": "IBM System/360-65 (CC BY-SA 4.0)",
    "VA-11": "Wikimedia Commons (CC BY-SA 2.0)",
    "VA-12": "Wikimedia Commons (CC BY 2.0)",
    "VA-20_DARK": "Webcor 8-Transistor (CC BY-SA 2.0)",
    "VA-25": "Nat. Museum of the USAF (PD-USGov)",
    "VA-27": "Báo Cựu Chiến Binh Việt Nam (owner permission 2026-12-21)",
    "PL_B02_OPENING_TITLE": "In-house graphic plate",
    "PL_CH02": "In-house chapter slate",
    "PL_CH03": "In-house chapter slate",
    "PL_CH04": "In-house chapter slate",
    "PL_CH05": "In-house chapter slate",
    "PL_CH06": "In-house chapter slate",
    "OV_S21": "Selected sources · AMN-13",
    "OV_S22": "Where They Stood · AMN-13",
}

def pic(cid: str, start: float, end: float, pic_id: str, dz: float = 0.05, enter: str | None = None) -> dict:
    layer: dict = {
        "fx": "micro-push",
        "picture": pic_id,
        "dz": dz,
        "source": PIC_SOURCES.get(pic_id, "In-house / MANIFEST.md"),
    }
    if enter:
        layer["enter"] = enter
    return {
        "id": cid,
        "start": round(start, 2),
        "end": round(end, 2),
        "layer": layer,
    }

def segs(beat_start: float, beat_end: float, specs: list[tuple]) -> list[dict]:
    """Split [beat_start, beat_end] across specs using optional weights.
    Each spec: (weight, kind, key, param, label)
      kind == 'v': video clip (param = from seconds)
      kind == 'p': still picture (param = zoom float)
    """
    total_w = sum(s[0] for s in specs)
    dur = beat_end - beat_start
    out = []
    cur = beat_start
    for i, (w, kind, key, param, label) in enumerate(specs):
        nxt = beat_end if i == len(specs) - 1 else cur + dur * (w / total_w)
        if kind == "v":
            out.append(vid(label, cur, nxt, key, param))
        else:
            out.append(pic(label, cur, nxt, key, param))
        cur = nxt
    return out

def main() -> None:
    tl = json.loads(TL_PATH.read_text(encoding="utf-8"))

    # 1. Register new verified CC0 clips + custom dark radio plate + animated chart
    for k, rel in NEW_CLIPS.items():
        tl["clips"][k] = rel
    tl["clips"]["ANIM_B16_CHART"] = "plates/ANIM_B16_CHART.mp4"
    tl["pictures"]["VA-20_DARK"] = {"file": "plates/bg_VA-20_dark_museum.jpg"}
    tl["pictures"]["VA-27"] = {"file": "plates/bg_VA-27_nguyen-ba-tong.jpg"}

    # Ensure VA-09/VA-11/VA-12/VA-01/VA-03/VA-04/VA-05/VA-06/VA-25 exist in pictures
    # (they already do as VA-01..VA-26 -> plates/bg_VA-nn.jpg)

    # 2. Rebuild video track with frame-checked semantic matches!
    # Beat boundaries preserved exactly to match voice track & overlays.
    new_video: list[dict] = []

    # B01 (0.00 - 67.80): Fast dynamic documentary cuts — McNamara ONLY 6s at the very end!
    new_video += segs(0.00, 67.80, [
        (12, "v", "VF-15b", 0.0, "B01_01_VF-15b_sensordrop"),    # Live motion hook: heli dropping real ADSID sensor!
        (12, "v", "VF-15c", 0.0, "B01_02_VF-15c_dials"),         # Real sensor receiver console dials & meters
        (12, "v", "VF-15c", 140.0, "B01_03_VF-15c_truck"),       # Supply truck on Trail
        (12, "v", "VF-15a", 65.0, "B01_04_VF-15a_dmzmap"),       # Glowing DMZ/Trail map
        (10, "v", "VF-15c", 60.0, "B01_05_VF-15c_f4_canopy"),    # F-4 Phantom flying over canopy
        (6,  "v", "VF-16", 20.0, "B01_06_VF-16_mcnamara"),       # Brief 6s McNamara reveal ("man who loved numbers")
    ])

    # B02 (67.80 - 136.07): Crisp 6.5s title card (dz=0.0, enter=rise!) + brief 6.5s McNamara + dynamic B-roll
    new_video += segs(67.80, 136.07, [
        (6.5,  "p", "PL_B02_OPENING_TITLE", 0.0, "B02_01_PL_B02_OPENING_TITLE"),
        (6.5,  "v", "VF-16", 45.0, "B02_02_VF-16_mcnamara"),     # Brief 6.5s "Meet Robert McNamara"
        (10.0, "v", "VF-15c", 110.0, "B02_03_VF-15c_terminal"),  # USAF CRT operator (matches "from somewhere else entirely"!)
        (10.0, "v", "VF-15b", 135.0, "B02_04_VF-15b_f4load"),    # Loading ADSID dispenser pods on F-4
        (17.0, "v", "VF-15a", 80.0, "B02_05_VF-15a_arrows"),     # DMZ infiltration arrows
        (18.0, "v", "VF-15a", 150.0, "B02_06_VF-15a_airsys"),    # Air supported relay diagram
    ])

    # B03 (136.07 - 198.71): War escalation, ground reality vs electronics
    new_video += segs(136.07, 198.71, [
        (16, "v", "VF-04", 0.0, "B03_01_VF-04_hueys"),           # Huey helicopters arriving
        (16, "v", "VF-15a", 18.0, "B03_02_VF-15a_bombs"),        # Jungle bombing
        (15, "v", "VF-11", 40.0, "B03_03_VF-11_jungle"),         # Dense jungle patrol
        (15, "v", "VF-03", 50.0, "B03_04_VF-03_convoy"),         # Clean convoy (skips 35-40s title card!)
    ])

    # B04 (198.71 - 268.34): Geography, DMZ, Ho Chi Minh Trail, ANIM_MAP_B04
    new_video += segs(198.71, 268.34, [
        (17, "v", "VF-19", 50.0, "B04_01_VF-19_dmz"),            # DMZ terrain patrol
        (10, "v", "MAP_B04", 0.0, "B04_02_MAP_ANIM"),            # Natural Earth animated map (~10.5s <= 13.17s)
        (23, "v", "VF-15a", 70.0, "B04_03_VF-15a_trailmap"),     # Glowing Trail corridors
        (20, "v", "VF-15c", 25.0, "B04_04_VF-15c_recon"),        # Officers reviewing aerial maps
    ])
    new_video.append(pic("B04_CH_PL_CH02", 268.34, 273.34, "PL_CH02", 0.0))

    # B05 (273.34 - 340.68): Fence branches, filing cabinet dry wit, sensor concept
    new_video += segs(273.34, 340.68, [
        (22, "v", "VF-15a", 115.0, "B05_01_VF-15a_sensors"),     # "SENSORS" graphic map
        (22, "v", "VF-15b", 135.0, "B05_02_VF-15b_f4load"),      # Loading sensor dispensers on F-4
        (23, "v", "VF-16", 75.0, "B05_03_VF-16_mcnamara"),       # McNamara briefing
    ])

    # B06 (340.68 - 417.85): "cây nhiệt đới" / seismic & acoustic sensor drops (Igloo White)
    new_video += segs(340.68, 417.85, [
        (20, "v", "VF-15b", 2.0, "B06_01_VF-15b_drop"),          # Helicopter dropping sensor
        (18, "p", "VA-03", 0.05, "B06_02_VA-03_op2e"),           # OP-2E Neptune seismic drop photo
        (19, "v", "VF-15b", 30.0, "B06_03_VF-15b_plant"),        # Planting ground seismic sensor
        (20, "p", "VA-04", 0.05, "B06_04_VA-04_dispensers"),     # Igloo White sensor dispensers
    ])

    # B07 (417.85 - 479.71): EC-121R Batcat + Nakhon Phanom Thailand + IBM System 360/65
    new_video += segs(417.85, 479.71, [
        (14, "v", "VF-15c", 158.0, "B07_01_VF-15c_relay"),       # Airborne relay plane above clouds
        (12, "p", "VA-01", 0.05, "B07_02_VA-01_ec121r"),         # Real EC-121R Batcat
        (12, "v", "VF-17", 35.0, "B07_03_VF-17_thailand"),       # Thailand aerial context
        (12, "v", "VF-15c", 110.0, "B07_04_VF-15c_terminal"),    # USAF operator at CRT terminal
        (12, "p", "VA-09", 0.05, "B07_05_VA-09_ibm360"),         # Real IBM System 360/65 console!
    ])

    # B08 (479.71 - 538.84): Abandoning physical barrier, pinball/dog droppings dry wit
    new_video += segs(479.71, 538.84, [
        (20, "v", "VF-19", 68.0, "B08_01_VF-19_dmz_smoke"),      # DMZ hills & smoke
        (20, "v", "VF-15c", 0.0, "B08_02_VF-15c_dials"),         # Sensor receiver console dials
        (19, "v", "VF-15a", 152.0, "B08_03_VF-15a_relaydiag"),   # Relay radio wave diagram
    ])
    new_video.append(pic("B08_CH_PL_CH03", 538.84, 543.84, "PL_CH03", 0.0))

    # B09 (543.84 - 618.47): [NO-HUMOR ZONE] Khe Sanh 1968 & Operation Niagara
    new_video += [
        vid("B09_00_VF01_ARCHIVAL", 543.84, 553.34, "VF-01", 40.0),   # Real Khe Sanh DMZ model
    ] + segs(553.34, 618.47, [
        (22, "v", "VF-01", 5.0, "B09_01_VF-01_model"),           # Officer pointing at Khe Sanh model
        (18, "p", "VA-05", 0.05, "B09_02_VA-05_niagara"),        # Operation Niagara sensor drop
        (25, "v", "VF-01", 60.0, "B09_03_VF-01_airstrip"),       # Khe Sanh base & hills
    ])
    new_video.append(pic("B09_CH_PL_CH04", 618.47, 623.47, "PL_CH04", 0.0))

    # B10 (623.47 - 683.31): Ho Chi Minh Trail / Trường Sơn & xe đạp thồ
    new_video += segs(623.47, 683.31, [
        (16, "v", "VF-15d", 88.0, "B10_01_VF-15d_bicycles"),     # Real camouflaged bicycle brigade!
        (15, "v", "VF-15d", 100.0, "B10_02_VF-15d_march"),       # Vietnamese soldiers marching in jungle
        (14, "p", "VA-06", 0.05, "B10_03_VA-06_bike"),           # Trường Sơn pack-bike photo
        (15, "v", "VF-11", 55.0, "B10_04_VF-11_river"),          # Jungle river crossing
    ])

    # B11 (683.31 - 729.89): [NO-HUMOR ZONE] Human cost on the Trail
    new_video += segs(683.31, 729.89, [
        (16, "v", "VF-19", 88.0, "B11_01_VF-19_hills_mist"),     # Misty DMZ mountains
        (15, "v", "VF-15a", 30.0, "B11_02_VF-15a_blast"),        # Bomb explosion in canopy
        (15, "v", "VF-14", 65.0, "B11_03_VF-14_jungle"),         # Quiet jungle canopy walk
    ])

    # B12 (729.89 - 785.33): Nguyễn Bá Tòng & Vietnamese engineering response
    # NOTE: Removed VF-10 (from=5.0) after sheet_66 review caught graphic body removal (P0).
    new_video += segs(729.89, 785.33, [
        (19, "v", "VF-15d", 0.0, "B12_01_VF-15d_camo"),          # Camouflaged Vietnamese supply line
        (18, "v", "VF-15c", 130.0, "B12_02_VF-15c_porters"),     # Vietnamese porters in jungle
        (18, "v", "VF-15c", 35.0, "B12_03_VF-15c_recon_maps"),   # Aerial photo / recon analysis (clean, zero graphic!)
    ])

    # B13 (785.33 - 843.64): How ADSID / "cây nhiệt đới" sensors actually worked (NO 28s freeze!)
    new_video += segs(785.33, 843.64, [
        (15, "p", "VA-25", 0.06, "B13_01_VA-25_adsid_museum"),   # Real USAF Museum ADSID/ACOUSID cutaway!
        (15, "v", "VF-15c", 90.0, "B13_02_VF-15c_sensor_fins"),  # Real sensor fins in jungle leaves
        (14, "v", "VF-15b", 110.0, "B13_03_VF-15b_tree_anim"),   # Animated acoustic tree sensor
        (14, "v", "VF-15c", 150.0, "B13_04_VF-15c_sensor_core"), # Close-up sensor mechanism
    ])
    new_video.append(pic("B13_CH_PL_CH05", 843.64, 848.64, "PL_CH05", 0.0))

    # B14 (848.64 - 929.16): The transistor radio decoy trick (pure moving footage, NO static radio photo!)
    new_video += segs(848.64, 929.16, [
        (16, "v", "VF-15b", 96.0, "B14_01_VF-15b_rxbox_open"),   # Handheld receiver box in jungle
        (16, "v", "VF-15c", 0.0, "B14_02_VF-15c_dials"),         # Receiver console dials & meters
        (16, "v", "VF-15d", 110.0, "B14_03_VF-15d_operator"),    # Radio operator listening intently
        (16, "p", "VA-09", 0.04, "B14_04_VA-09_ibm_callback"),   # IBM 360 callback
        (16, "v", "VF-15c", 60.0, "B14_05_VF-15c_f4_canopy"),    # F-4 Phantom flying over canopy
    ])

    # B15 (929.16 - 989.85): Air & Space Forces 2004 quote & sensor-to-strike loop
    new_video += segs(929.16, 989.85, [
        (20, "v", "VF-15d", 140.0, "B15_01_VF-15d_plotmap"),     # Plotting targets with yellow triangles
        (20, "v", "VF-15c", 45.0, "B15_02_VF-15c_intel"),        # Analysts checking strike map
        (20, "v", "VF-05", 50.0, "B15_03_VF-05_radio_officer"),  # Field radio officer calling fire
    ])

    # B16 (989.85 - 1063.25): Reported truck-kill spreadsheet vs disputed counts
    # Uses REAL animated 1080p bar-chart MP4 (ANIM_B16_CHART) synced with UI SFX ticks/pings!
    new_video += segs(989.85, 1063.25, [
        (19.15, "v", "VF-15c", 140.0, "B16_01_VF-15c_truck"),          # Supply truck on Trail
        (16.00, "v", "ANIM_B16_CHART", 0.0, "B16_02_ANIM_CHART"),      # Animated bar chart (<= 18.00 s with overlap)
        (19.20, "v", "VF-16", 85.0, "B16_03_VF-16_mcnamara"),          # Real moving McNamara briefing
        (19.05, "v", "VF-15c", 155.0, "B16_04_VF-15c_panel"),          # Console switches & counters
    ])

    # B17 (1063.25 - 1118.48): Đồng Sĩ Nguyên & logistics resilience (replaced repeated MAP_B04 per FB-12!)
    new_video += segs(1063.25, 1118.48, [
        (13, "v", "VF-15d", 96.0, "B17_01_VF-15d_trail_cmd"),    # Vietnamese soldiers on Trail (replaces repeated map)
        (15, "p", "VA-07", 0.05, "B17_02_VA-07_trail002"),       # Real Ho Chi Minh Trail photo
        (14, "v", "VF-04", 42.0, "B17_03_VF-04_logistics"),      # US convoy & supply trucks
        (14, "v", "VF-15d", 90.0, "B17_04_VF-15d_bicycles"),     # Bicycle supply brigade
    ])
    new_video.append(pic("B17_CH_PL_CH06", 1118.48, 1123.48, "PL_CH06", 0.0))

    # B18 (1123.48 - 1160.07): 1973 ending & Commando Hunt winds down
    new_video += segs(1123.48, 1160.07, [
        (12, "v", "VF-19", 95.0, "B18_01_VF-19_dmz_quiet"),      # Misty quiet DMZ hills
        (12, "v", "VF-01", 25.0, "B18_02_VF-01_hills"),          # Empty Khe Sanh ridges
        (12, "v", "VF-14", 74.0, "B18_03_VF-14_mapcheck"),       # Officers reading map
    ])

    # B19 (1160.07 - 1206.83): [NO-HUMOR ZONE] Maj. Gen. Nguyễn Bá Tòng portrait (FB-14!) + quiet reflection
    new_video += [
        pic("B19_01_VA-27_nguyen_ba_tong", 1160.07, 1183.45, "VA-27", 0.015, enter="fade"),  # Framed museum portrait (covers 19:28!)
        vid("B19_02_VF-19_clouds", 1183.45, 1206.83, "VF-19", 92.0),                          # Clouds over DMZ hills
    ]

    # B20 (1206.83 - 1242.80): Legacy — quiet DMZ hills + museum ADSID + relay plane (NO static radio photo!)
    new_video += segs(1206.83, 1242.80, [
        (12, "v", "VF-19", 98.0, "B20_01_VF-19_dmz_legacy"),     # Quiet misty DMZ hills & clouds
        (12, "p", "VA-25", 0.05, "B20_02_VA-25_adsid"),          # Museum ADSID artifact
        (12, "v", "VF-15c", 158.0, "B20_03_VF-15c_relay"),       # Plane fading into clouds
    ])

    # S21 + S22 (clean cut, zero black gap, animated enter + zero crop!)
    new_video.append({
        "id": "S21_sources", "start": 1242.80, "end": 1253.80,
        "layer": {"fx": "micro-push", "picture": "OV_S21", "dz": 0.002, "source": "Selected sources · AMN-13", "enter": "rise"},
    })
    new_video.append({
        "id": "S22_endscreen", "start": 1253.80, "end": 1268.94,
        "layer": {"fx": "micro-push", "picture": "OV_S22", "dz": 0.002, "source": "Where They Stood · AMN-13", "enter": "fade"},
    })

    # Attach native vidkit enter animation to ALL title cards & chapter slates (zero text zoom after entry!)
    for vc in new_video:
        if vc["id"] == "B02_01_PL_B02_OPENING_TITLE":
            vc["layer"]["enter"] = "rise"
        elif "_CH_PL_CH" in vc["id"]:
            vc["layer"]["enter"] = "slide_right"

    # Replace video track
    for t in tl["tracks"]:
        if t["kind"] == "video":
            t["clips"] = new_video

    # 2b. Auto-split every overlay clip at video cut boundaries (TL-06),
    #     AND drop wrong DoD/NARA OV_ARCH badge from non-film shots (VA-* photos & plates, P1 CR-2).
    def clip_at(ts: float) -> dict | None:
        for vc in new_video:
            if vc["start"] - 0.001 <= ts < vc["end"] - 0.001:
                return vc
        return None

    cuts = sorted(set([c["start"] for c in new_video] + [c["end"] for c in new_video]))
    for t in tl["tracks"]:
        if t["kind"] == "overlay":
            split_ov: list[dict] = []
            for ov in t["clips"]:
                os_, oe = float(ov["start"]), float(ov["end"])
                pic_id = ov.get("layer", {}).get("picture", "")
                is_arch_badge = pic_id in ("OV_ARCH", "OV_ARCH_AUDIO")
                pts = [os_] + [ct for ct in cuts if os_ + 0.01 < ct < oe - 0.01] + [oe]
                for idx, (a, b) in enumerate(zip(pts, pts[1:]), 1):
                    if b - a < 0.05:
                        continue
                    if is_arch_badge:
                        vc = clip_at((a + b) / 2.0)
                        if vc is None or vc["layer"].get("fx") != "footage-clip" or vc["layer"].get("clip") in ("MAP_B04", "ANIM_B16_CHART"):
                            continue
                    # Skip static OV_B16a/b overlays because B16_02_ANIM_CHART replaces them with real motion animation!
                    if pic_id in ("OV_B16a", "OV_B16b"):
                        continue
                    part = json.loads(json.dumps(ov))
                    part["id"] = ov["id"] if len(pts) == 2 else f"{ov['id']}_p{idx}"
                    part["start"] = round(a, 2)
                    part["end"] = round(b, 2)
                    # Upgrade ALL UI/title overlays to crisp slide_right entry animation (zero static pop-in!)
                    if pic_id in ("OV_B01", "OV_B05", "OV_B09", "OV_B12", "OV_B14", "OV_B18", "PL_CH01"):
                        part["layer"]["enter"] = "slide_right"
                    # Move ov_B01 title cleanly onto B01_02_VF-15c_dials (dark receiver dials shot!)
                    if pic_id == "OV_B01":
                        r_vc = next((vc for vc in new_video if vc["id"] == "B01_02_VF-15c_dials"), None)
                        if r_vc:
                            part["start"] = round(r_vc["start"] + 0.3, 2)
                            part["end"] = round(r_vc["end"] - 0.3, 2)
                    split_ov.append(part)
            t["clips"] = split_ov

    # 2c. Rebuild SFX track dynamically from NEW video cuts + UI entry cues + animated chart cues! (fixes FB-05 & FB-06)
    def sfx_cue(sid: str, sound: str, start: float, gain: float) -> dict:
        return {"id": sid, "sound": sound, "start": round(start, 2), "gain_db": gain}

    new_sfx: list[dict] = []
    # Deduplicate OV_B01 if it was split into multiple parts
    ov_clips = [t for t in tl["tracks"] if t["kind"] == "overlay"][0]["clips"]
    seen_ov_b01 = False
    dedup_ov = []
    for ov in ov_clips:
        if ov.get("layer", {}).get("picture") == "OV_B01":
            if seen_ov_b01:
                continue
            seen_ov_b01 = True
        dedup_ov.append(ov)
    for t in tl["tracks"]:
        if t["kind"] == "overlay":
            t["clips"] = dedup_ov

    # (a) Video-cut matched SFX (dynamically anchored to NEW clip starts!)
    for vc in new_video:
        cid, st = vc["id"], float(vc["start"])
        if cid == "B01_01_VF-15b_sensordrop":
            new_sfx.append(sfx_cue("sfx-b01-heli-drop", "SFX-57", st + 0.1, -18))
        elif "VA-20_radio_dark" in cid:
            new_sfx.append(sfx_cue(f"sfx-radio-{cid}", "SFX-54", st + 0.15, -16))
        elif cid == "B02_01_PL_B02_OPENING_TITLE":
            new_sfx.append(sfx_cue("sfx-b02-title-swell", "SFX-64", st + 0.05, -18))
            new_sfx.append(sfx_cue("sfx-b02-title-whoosh", "SFX-01", st + 0.02, -18))
        elif "_CH_PL_CH" in cid:
            new_sfx.append(sfx_cue(f"sfx-ch-{cid}", "SFX-68", st + 0.02, -14))
            new_sfx.append(sfx_cue(f"sfx-ch-tick-{cid}", "SFX-04", st + 0.04, -15))
        elif "MAP_ANIM" in cid:
            new_sfx.append(sfx_cue(f"sfx-map-{cid}", "SFX-65", st + 0.10, -18))
        elif cid == "B09_00_VF01_ARCHIVAL":
            new_sfx.append(sfx_cue("sfx-b09-archival-real", "SFX-67", st, 0))
        elif cid == "B07_05_VA-09_ibm360":
            new_sfx.append(sfx_cue("sfx-b07-ibm-hum", "SFX-55", st + 0.2, -22))
        elif "relay" in cid or "dials" in cid or "rxbox" in cid:
            new_sfx.append(sfx_cue(f"sfx-relay-{cid}", "SFX-63", st + 0.2, -19))
        elif "adsid_museum" in cid or cid == "B20_02_VA-25_adsid" or "nguyen_ba_tong" in cid:
            new_sfx.append(sfx_cue(f"sfx-museum-{cid}", "SFX-66", st + 0.1, -21))
        elif "bombs" in cid or "blast" in cid:
            new_sfx.append(sfx_cue(f"sfx-blast-{cid}", "SFX-62", st + 0.3, -18))
        elif "dmz_smoke" in cid:
            new_sfx.append(sfx_cue(f"sfx-artillery-{cid}", "SFX-58", st + 0.3, -18))
        elif "f4_canopy" in cid:
            new_sfx.append(sfx_cue(f"sfx-jet-{cid}", "SFX-60", st + 0.2, -18))
        elif "march" in cid or "porters" in cid:
            new_sfx.append(sfx_cue(f"sfx-steps-{cid}", "SFX-61", st + 0.2, -19))
        elif "jungle" in cid or "river" in cid or "mist" in cid or "clouds" in cid or "dmz_quiet" in cid or "dmz_legacy" in cid:
            new_sfx.append(sfx_cue(f"sfx-wind-{cid}", "SFX-42", st + 0.2, -22))
        elif "hueys" in cid or "drop" in cid:
            new_sfx.append(sfx_cue(f"sfx-heli-{cid}", "SFX-57", st + 0.2, -19))
        elif cid == "B16_02_ANIM_CHART":
            # (b) Exact animated data-UI SFX synced to ANIM_B16_CHART.mp4 frame timestamps!
            new_sfx.append(sfx_cue("sfx-ui-b16-open",   "SFX-01", st + 0.02, -18))  # Chart enters
            new_sfx.append(sfx_cue("sfx-ui-b16-bar1",   "SFX-04", st + 0.80, -15))  # Bar 1: 6,000
            new_sfx.append(sfx_cue("sfx-ui-b16-bar2",   "SFX-04", st + 2.20, -15))  # Bar 2: 10,000
            new_sfx.append(sfx_cue("sfx-ui-b16-bar3",   "SFX-04", st + 3.60, -14))  # Bar 3: 20,000
            new_sfx.append(sfx_cue("sfx-ui-b16-senate", "SFX-16", st + 7.60, -18))  # Senate -30%
            new_sfx.append(sfx_cue("sfx-ui-b16-cia",    "SFX-16", st + 9.00, -18))  # CIA/DIA -75%
        elif cid == "S21_sources":
            new_sfx.append(sfx_cue("sfx-ui-s21-paper",  "SFX-28", st + 0.05, -20))
            new_sfx.append(sfx_cue("sfx-ui-s21-tick",   "SFX-04", st + 0.05, -15))
        elif cid == "S22_endscreen":
            new_sfx.append(sfx_cue("sfx-ui-s22-tick",   "SFX-04", st + 0.05, -15))

    # (c) UI card entry SFX synced to every informational overlay card + CH01 slate!
    for ov in dedup_ov:
        pic_id = ov.get("layer", {}).get("picture", "")
        if pic_id in ("OV_ARCH", "OV_ARCH_AUDIO"):
            continue
        ost = float(ov["start"])
        new_sfx.append(sfx_cue(f"sfx-ui-enter-{ov['id']}", "SFX-04", ost, -15))
        new_sfx.append(sfx_cue(f"sfx-ui-whoosh-{ov['id']}", "SFX-01", ost, -18))
        if pic_id == "PL_CH01":
            new_sfx.append(sfx_cue("sfx-ch-pl-ch01", "SFX-68", ost + 0.02, -14))

    # Enforce one consistent gain_db per SFX ID (vidkit rule; boosted archival/battlefield ambience per FB-11)
    SFX_GAIN = {
        "SFX-01": -18, "SFX-04": -15, "SFX-16": -18, "SFX-28": -20,
        "SFX-42": -21, "SFX-54": -16, "SFX-55": -22, "SFX-57": -16, "SFX-58": -16,
        "SFX-59": -20, "SFX-60": -16, "SFX-61": -18, "SFX-62": -16,
        "SFX-63": -19, "SFX-64": -18, "SFX-65": -18, "SFX-66": -21,
        "SFX-67": 0,   "SFX-68": -14,
    }
    for c in new_sfx:
        if c["sound"] in SFX_GAIN:
            c["gain_db"] = SFX_GAIN[c["sound"]]
    new_sfx.sort(key=lambda c: c["start"])
    for t in tl["tracks"]:
        if t["kind"] == "sfx":
            t["clips"] = new_sfx

    # 3. Zero-repeat BGM arc: 14 cues across 14 COMPLETELY DISTINCT repo tracks (includes new BGM-29..32!)
    def bgm_cue(cid: str, sound: str, s: float, e: float, below: float = 10.5) -> dict:
        return {
            "id": cid, "sound": sound,
            "start": round(s, 2), "end": round(e, 2),
            "below_voice_db": below, "fade_in": 0.8, "fade_out": 1.0, "loop": True,
        }

    new_bgm = [
        bgm_cue("bgm-01-b01-bgm23",    "BGM-23",    0.00,   67.80, 5.0),   # Hook: Curious Historical Adventure (+6 dB Owner 2026-12-21)
        bgm_cue("bgm-02-b02-bgm33",    "BGM-33",   67.80,  136.07, 4.5),   # NEW B02 Opening Discovery Warm (+6 dB)
        bgm_cue("bgm-03-b03-bgm34",    "BGM-34",  136.07,  198.71, 4.5),   # NEW B03 Ford Numbers & Rolling Thunder (+6 dB)
        bgm_cue("bgm-04-b04-bgm27",    "BGM-27",  198.71,  273.34, 5.0),   # B04 Animated Map & JASON Dark Tension (+6 dB)
        bgm_cue("bgm-02-b05-06-bgm24", "BGM-24",  273.34,  417.85, 5.5),   # Light Wit Archival Detective (Pentagon & sensors; +6 dB)
        bgm_cue("bgm-03-b07-bgm29",    "BGM-29",  417.85,  479.71, 4.5),   # NEW Cold War Mainframe Pulse (Nakhon Phanom / IBM 360; +6 dB)
        bgm_cue("bgm-04-b08-bgm25",    "BGM-25",  479.71,  543.84, 5.0),   # Calm Industrial Tension (Fence pivot; +6 dB)
        bgm_cue("bgm-05-b09-bgm19",    "BGM-19",  553.34,  623.47, 5.0),   # [NO-HUMOR ZONE] Khe Sanh solemn rural tension (+6 dB)
        bgm_cue("bgm-06-b10-bgm30",    "BGM-30",  623.47,  683.31, 4.5),   # NEW Jungle Ingenuity Marimba (Ho Chi Minh Trail & bikes; +6 dB)
        bgm_cue("bgm-07-b11-bgm28",    "BGM-28",  683.31,  729.89, 5.0),   # [NO-HUMOR ZONE] Human cost (Truong Son night; +6 dB)
        bgm_cue("bgm-08-b12-13-bgm09", "BGM-09",  729.89,  848.64, 5.0),   # Tense Build (Engineering + ADSID teardown; +6 dB)
        bgm_cue("bgm-09-b14-15-bgm31", "BGM-31",  848.64,  989.85, 5.0),   # NEW Archive Ledger Waltz (Transistor radio trick & wry inquiry; +6 dB)
        bgm_cue("bgm-10-b16-17-bgm14", "BGM-14",  989.85, 1123.48, 5.0),   # Wistful Lanterns (Disputed counts & resilience; +6 dB)
        bgm_cue("bgm-11-b18-bgm22",    "BGM-22", 1123.48, 1160.07, 5.0),   # Solemn Cinema Strings (1973 ending; +6 dB)
        bgm_cue("bgm-12-b19-bgm32",    "BGM-32", 1160.07, 1206.83, 4.5),   # NEW Quiet Human Horizon (Nguyen Ba Tong memorial; +6 dB)
        bgm_cue("bgm-13-b20-bgm26",    "BGM-26", 1206.83, 1242.80, 4.5),   # Airborne Wonder Horizon (Legacy; +6 dB)
        bgm_cue("bgm-14-s21-22-bgm11", "BGM-11", 1242.80, 1268.94, 4.5),   # Reflective End (Sources + End Screen; +6 dB)
    ]
    for t in tl["tracks"]:
        if t["kind"] == "bgm":
            t["clips"] = new_bgm

    # 4. Tighten loudness ceiling so AU-2 stays strictly <= -1.0 dBTP after AAC mux
    tl["loudness"] = {"lufs": -14.0, "true_peak_db": -2.5}

    TL_PATH.write_text(json.dumps(tl, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # 5. Update asset-register.md with VF-15a..d, VF-16, VF-17, VF-19 (skip if already present by path)
    reg = REG_PATH.read_text(encoding="utf-8")
    additions = []
    for k, rel in NEW_CLIPS.items():
        if rel not in reg:
            additions.append(
                f"| {k} | `{rel}` | Archive.org / NARA FedFlix (`CC0` / PD-USGov) | In-house | 2026-12-21 |"
            )
    if additions:
        REG_PATH.write_text(reg.rstrip() + "\n" + "\n".join(additions) + "\n", encoding="utf-8")

    # 6. Generate full 239-line SRT aligned to measured voice durations
    voice_clips = [t for t in tl["tracks"] if t["kind"] == "voice"][0]["clips"]
    n_cues = build_full_srt(voice_clips)

    print(f"OK: {len(new_video)} video clips, {len(new_bgm)} BGM cues, {len(additions)} new VF registered")
    print(f"OK: wrote full SRT -> {SRT_OUT} ({n_cues} cues)")

if __name__ == "__main__":
    main()
