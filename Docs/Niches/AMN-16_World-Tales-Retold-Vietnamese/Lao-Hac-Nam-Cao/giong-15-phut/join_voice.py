#!/usr/bin/env python3
"""Agent 5/10: ghep joined-voice.wav Lão Hạc 15 phut + timing.json/csv.
Khong xuat MP3 cuoi, khong loudnorm cuoi.
Gap: cung canh cung nguoi 0.28 / doi nguoi 0.38 / doi canh 0.65
(canh dich >=45: 0.80) / cuoi 1.0. Nguoi = speaker bo phan trong ngoac
(Ông giáo (dẫn) = Ông giáo).
Show-meme VO-062: cua so 12.6s bat dau ngay khi VO-061 ket thuc
(thay gap doi canh quanh doan show), nhac synth loop duck duoi giong,
giong vao o +1.20s (khong keo cham), nhac fade out het cua so,
VO-063 (canh 28) bat dau dung cuoi cua so, khong con nhac.
"""
import csv, hashlib, json, re, wave
from pathlib import Path
import numpy as np

BASE = Path(__file__).resolve().parent
MUSIC = BASE.parent / "meme-cau-vang" / "nhac-meme-cau-vang-quay-bar.wav"
SR = 48000
SHOW_WINDOW_S = 12.6
SHOW_VOICE_OFFSET_S = 1.20

def sha256(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def base_speaker(s): return re.sub(r"\s*\(.*\)$", "", s)

def read_wav_mono(p):
    with wave.open(str(p), "rb") as w:
        assert w.getframerate() == SR and w.getsampwidth() == 2, p
        n, ch = w.getnframes(), w.getnchannels()
        a = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64) / 32768.0
    if ch > 1: a = a.reshape(-1, ch).mean(axis=1)
    return a

# --- check cheo Agent 3+4 ---
lines_voice = json.loads((BASE / "lines-voice.json").read_text(encoding="utf-8"))
t1 = json.loads((BASE / "timing-part1.json").read_text(encoding="utf-8"))
t2 = json.loads((BASE / "timing-part2.json").read_text(encoding="utf-8"))
assert t1["errors"] == [] and t2["errors"] == []
timed = t1["lines"] + t2["lines"]
assert len(lines_voice) == len(timed) == 145
assert [x["code"] for x in timed] == [f"VO-{i:03d}" for i in range(1, 146)]
fields = ["code", "scene", "speaker", "voice", "expr", "speed", "pitch",
          "gain", "target_cps", "text", "tts_text", "note"]
voice_audio, checks = [], []
for lv, tm in zip(lines_voice, timed):
    for f in fields: assert lv[f] == tm[f], (lv["code"], f)
    p = BASE / tm["file"]
    assert sha256(p) == tm["sha256_wav"] and p.stat().st_size == tm["wav_bytes"], tm["code"]
    a = read_wav_mono(p)
    assert abs(len(a) / SR - tm["dur_s"]) <= 0.001, tm["code"]
    voice_audio.append(a); checks.append(tm)
total_voice_s = sum(len(a) for a in voice_audio) / SR
assert abs(total_voice_s - 836.004) < 0.01, total_voice_s
print(f"check cheo OK: 145 VO, tong giong {total_voice_s:.3f}s")

# --- gap + onset (theo mau, chinh xac) ---
gaps, gap_types = [], []  # gap sau moi cau, tru cau cuoi la 1.0
for i, (a, b) in enumerate(zip(timed, timed[1:])):
    if a["code"] == "VO-061":
        g, t = SHOW_VOICE_OFFSET_S, "show-meme intro (nhac mo, truoc giong VO-062)"
    elif a["code"] == "VO-062":
        g = SHOW_WINDOW_S - SHOW_VOICE_OFFSET_S - len(voice_audio[i]) / SR
        t = "show-meme tail (nhac ket + fade out, het cua so 12.6s vao canh 28)"
    elif str(a["scene"]) != str(b["scene"]):
        g = 0.80 if isinstance(b["scene"], int) and b["scene"] >= 45 else 0.65
        t = f"doi canh ({g:.2f}s)"
    elif base_speaker(a["speaker"]) != base_speaker(b["speaker"]):
        g, t = 0.38, "doi nguoi (0.38s)"
    else:
        g, t = 0.28, "cung canh cung nguoi (0.28s)"
    gaps.append(g); gap_types.append(t)
gaps.append(1.0); gap_types.append("cuoi (1.0s)")

onsets, tcur = [], 0.0
for a, g in zip(voice_audio, gaps):
    onsets.append(tcur); tcur += len(a) / SR + g
total_s = tcur
show_start = onsets[61] - SHOW_VOICE_OFFSET_S   # VO-062 onset - offset
show_end = show_start + SHOW_WINDOW_S
assert abs(onsets[62] - show_end) < 1e-6        # VO-063 dung cuoi cua so

# --- nhac show-meme: loop + envelope duck ---
music = read_wav_mono(MUSIC)
n_show = int(round(SHOW_WINDOW_S * SR))
looped = np.tile(music, int(np.ceil(n_show / len(music))))[:n_show].copy()
# crossfade 30ms quanh diem noi loop de tranh click
xf = int(0.03 * SR)
for seam in range(len(music), n_show, len(music)):
    lo, hi = seam - xf // 2, seam + xf // 2
    if hi <= n_show:
        wgt = np.linspace(0, 1, hi - lo)
        looped[lo:hi] = looped[lo:hi] * (1 - wgt) + np.roll(looped, -len(music))[lo:hi] * wgt
env = np.full(n_show, 10 ** (-8 / 20))                       # mo/ket: -8 dB
v0 = int(round(SHOW_VOICE_OFFSET_S * SR)); v1 = v0 + len(voice_audio[61])
duck = 10 ** (-16 / 20)                                       # duoi giong: -16 dB
ramp = int(0.35 * SR)
env[v0:v1] = duck
env[v0 - ramp:v0] = np.linspace(env[v0 - ramp], duck, ramp)
env[v1:v1 + ramp] = np.linspace(duck, env[v1 + ramp], ramp)
fi, fo = int(0.4 * SR), int(0.9 * SR)
env[:fi] *= np.linspace(0, 1, fi)
env[-fo:] *= np.linspace(1, 0, fo)
show_mix = looped * env
show_mix[v0:v1] += voice_audio[61]                            # giong nguyen toc do

# --- ghep ---
out = np.zeros(int(round(total_s * SR)), dtype=np.float64)
for a, onset in zip(voice_audio, onsets):
    s = int(round(onset * SR)); out[s:s + len(a)] += a
# thay doan show (VO-062 + nhac quanh) bang show_mix; phan giong da cong o tren
s_show = int(round(show_start * SR))
out[s_show:s_show + n_show] = show_mix
peak = float(np.max(np.abs(out)))
assert peak < 0.999, peak
pcm = np.round(np.clip(out, -1, 1) * 32767).astype(np.int16)
joined = BASE / "joined-voice.wav"
# Ghi sparse: bo qua (seek) cac khoang lang toan 0 de tiet kiem quota dia;
# noi dung file/SHA giong het ban ghi day.
import struct
data_bytes = len(pcm) * 2
header = (b"RIFF" + struct.pack("<I", 36 + data_bytes) + b"WAVEfmt " +
          struct.pack("<IHHIIHH", 16, 1, 1, SR, SR * 2, 2, 16) +
          b"data" + struct.pack("<I", data_bytes))
segments = [(int(round(o * SR)), int(round(o * SR)) + len(a))
            for a, o in zip(voice_audio, onsets)]
segments[61] = (s_show, s_show + n_show)  # doan show gom ca nhac
with open(joined, "wb") as f:
    f.write(header)
    for s, e in segments:
        f.seek(44 + s * 2); f.write(pcm[s:e].tobytes())
    f.truncate(44 + data_bytes)

# --- timing.json / .csv ---
rows = []
for i, tm in enumerate(timed):
    dur = len(voice_audio[i]) / SR
    rows.append({
        "code": tm["code"], "scene": tm["scene"], "speaker": tm["speaker"],
        "voice": tm["voice"], "expr": tm["expr"], "speed": tm["speed"],
        "pitch": tm["pitch"], "gain_db": tm["gain"], "target_cps": tm["target_cps"],
        "text": tm["text"], "tts_text": tm["tts_text"], "note": tm["note"],
        "file": tm["file"], "dur_s": round(dur, 3),
        "onset_s": round(onsets[i], 3), "end_s": round(onsets[i] + dur, 3),
        "gap_after_s": round(gaps[i], 3), "gap_type": gap_types[i],
        "chars": tm["chars"], "words": tm["words"],
        "chars_per_sec": tm["chars_per_sec"], "sha256_wav": tm["sha256_wav"],
    })
from collections import Counter
meta = {
    "work": "Lão Hạc bản 15 phút", "stage": "joined-voice (chua MP3 cuoi/loudnorm cuoi)",
    "vo_count": 145, "scenes": 64,
    "total_voice_dur_s": round(total_voice_s, 3),
    "total_gap_s": round(sum(gaps), 3),
    "duration_s": round(total_s, 3),
    "gap_rules": "cung canh cung nguoi 0.28 / doi nguoi 0.38 / doi canh 0.65 "
                 "(canh dich >=45: 0.80) / cuoi 1.0; nguoi = speaker bo phan ngoac",
    "gap_counts": dict(Counter(gap_types)),
    "show_meme": {
        "code": "VO-062", "window_s": SHOW_WINDOW_S,
        "window_start_s": round(show_start, 3), "window_end_s": round(show_end, 3),
        "voice_onset_s": round(onsets[61], 3), "voice_offset_in_window_s": SHOW_VOICE_OFFSET_S,
        "voice_dur_s": round(len(voice_audio[61]) / SR, 3),
        "music_file": "../meme-cau-vang/nhac-meme-cau-vang-quay-bar.wav",
        "music_sha256": sha256(MUSIC), "music_src_dur_s": round(len(music) / SR, 3),
        "music_treatment": "loop (crossfade 30ms diem noi), downmix mono, "
                           "gain -8dB mo/ket, duck -16dB duoi giong (ramp 0.35s), "
                           "fade in 0.4s, fade out 0.9s cuoi cua so, tat han khi vao canh 28; "
                           "giong khong keo cham",
    },
    "joined_file": "joined-voice.wav", "sample_rate": SR, "channels": 1,
    "peak": round(peak, 4), "joined_bytes": joined.stat().st_size,
    "joined_sha256": sha256(joined),
    "source_timing": ["timing-part1.json", "timing-part2.json"],
    "note": "Chi giong + nhac show-meme; chua nhac nen toan tap, chua loudnorm/MP3 cuoi, chua QC nghe tai nguoi.",
}
(BASE / "timing.json").write_text(json.dumps({**meta, "lines": rows},
    ensure_ascii=False, indent=1), encoding="utf-8")
with open(BASE / "timing.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["code", "scene", "speaker", "voice", "speed", "pitch", "gain_db",
                "dur_s", "onset_s", "end_s", "gap_after_s", "gap_type",
                "chars", "chars_per_sec", "text"])
    for r in rows:
        w.writerow([r[k] for k in ["code", "scene", "speaker", "voice", "speed",
                    "pitch", "gain_db", "dur_s", "onset_s", "end_s", "gap_after_s",
                    "gap_type", "chars", "chars_per_sec", "text"]])
print(json.dumps(meta, ensure_ascii=False, indent=1))
