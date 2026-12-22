#!/usr/bin/env python3
"""Agent 4/10 Lao Hac 15 phut: TTS VO-074..VO-145.
Pipeline nhu ban toan tap build_giong_toan_tap.py:
 tts vi dung voice/speed/tts_text trong lines-voice.json,
 trim lang, adeclick/fade, rubberband pitch, compressor/gain,
 chuan hoa tung dong -18 LUFS (2 vong), tempo nhe ve target_cps
 clamp 0.85-1.20, fade cuoi.
Resume: raw/VO-xxx.mp3 da co (>3000 byte) thi khong goi TTS lai;
 vo/VO-xxx.wav dung lai tu raw (re, dam bao dung tham so).
Khong ghep MP3 cuoi.
Dung: python3 build_tts_part2.py [start] [end]  (mac dinh 74 145)
"""
import subprocess, pathlib, json, hashlib, sys
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = pathlib.Path.home() / "workspace/your_files/Lao-Hac/giong-15-phut"
RAW = ROOT / "raw"; VO = ROOT / "vo"
RAW.mkdir(parents=True, exist_ok=True); VO.mkdir(parents=True, exist_ok=True)

start = int(sys.argv[1]) if len(sys.argv) > 1 else 74
end = int(sys.argv[2]) if len(sys.argv) > 2 else 145
rows_all = json.loads((ROOT / "lines-voice.json").read_text(encoding="utf-8"))
rows = rows_all[start - 1:end]
assert rows and rows[0]["code"] == f"VO-{start:03d}" and rows[-1]["code"] == f"VO-{end:03d}", \
    [r["code"] for r in rows[:2]]

def run(c, **k): subprocess.run(c, check=True, **k)
def dur_of(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", str(p)]))

def build_one(r):
    voice, speed, pitch, gain, cps = r["voice"], r["speed"], r["pitch"], r["gain"], r["target_cps"]
    tts = r["tts_text"]
    mp3 = RAW / f"{r['code']}.mp3"; wav = VO / f"{r['code']}.wav"
    resumed_raw = mp3.exists() and mp3.stat().st_size > 3000
    if not resumed_raw:
        last = ""
        for _ in range(3):
            p = subprocess.run(["/opt/hatch/bin/tts", "speak", "--language", "vi",
                "--voice", voice, "--speed", str(speed), "--output", str(mp3),
                "--text-stdin"], input=tts, text=True, capture_output=True, timeout=180)
            last = (p.stderr or p.stdout)[-300:]
            if p.returncode == 0 and mp3.exists() and mp3.stat().st_size > 3000: break
        else:
            raise RuntimeError(f"{r['code']} TTS fail: {last}")
    raw_dur = dur_of(mp3)
    trim = ("silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.03,"
            "areverse,silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.05,areverse,")
    filt = (f"aresample=48000,{trim}adeclick,afade=t=in:st=0:d=0.035,"
            f"rubberband=pitch={pitch},"
            f"acompressor=threshold=-16dB:ratio=4:attack=3:release=90,volume={gain}dB,adeclick")
    run(["ffmpeg", "-y", "-v", "error", "-i", str(mp3), "-af", filt,
         "-ar", "48000", "-ac", "1", str(wav)])
    # chuan hoa tung dong -18 LUFS (2 vong nhu ban toan tap), limiter chong vo
    for _ in range(2):
        meas = subprocess.run(["ffmpeg", "-i", str(wav), "-af",
            "loudnorm=I=-18:TP=-6:LRA=11:print_format=json", "-f", "null", "-"],
            capture_output=True, text=True).stderr
        mj = json.loads(meas[meas.rindex("{"):meas.rindex("}") + 1])
        ii = float(mj["input_i"])
        if ii == float("-inf") or ii < -60: break
        tmp = VO / f"{r['code']}-norm.wav"
        run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-af",
             f"volume={-18 - ii:.2f}dB,alimiter=limit=0.5:attack=5:release=50:level=false,adeclick,aresample=48000",
             "-ar", "48000", "-ac", "1", str(tmp)])
        tmp.replace(wav)
    # tempo nhe ve target_cps (clamp 0.85-1.20)
    dur = dur_of(wav); target = len(r["text"]) / cps
    factor = max(0.85, min(1.20, dur / target))
    applied = factor if abs(factor - 1) > 0.02 else 1.0
    if applied != 1.0:
        tmp = VO / f"{r['code']}-tempo.wav"
        run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-af",
             f"rubberband=tempo={factor:.4f},adeclick,aresample=48000",
             "-ar", "48000", "-ac", "1", str(tmp)])
        tmp.replace(wav); dur = dur_of(wav)
    tmp = VO / f"{r['code']}-fo.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-af",
         "areverse,afade=t=in:st=0:d=0.03,areverse,adeclick",
         "-ar", "48000", "-ac", "1", str(tmp)])
    tmp.replace(wav); dur = dur_of(wav)
    return {**r, "gain_db": gain, "resumed_raw": resumed_raw,
            "raw_dur_s": round(raw_dur, 3), "dur_s": round(dur, 3),
            "target_dur_s": round(target, 3), "tempo_factor": round(applied, 4),
            "chars": len(r["text"]), "words": len(r["text"].split()),
            "chars_per_sec": round(len(r["text"]) / dur, 2),
            "file": f"vo/{r['code']}.wav", "raw_file": f"raw/{r['code']}.mp3",
            "raw_bytes": mp3.stat().st_size, "wav_bytes": wav.stat().st_size,
            "sha256_raw": hashlib.sha256(mp3.read_bytes()).hexdigest(),
            "sha256_wav": hashlib.sha256(wav.read_bytes()).hexdigest()}

metas, errors = {}, []
with ThreadPoolExecutor(max_workers=5) as ex:
    futs = {ex.submit(build_one, r): r["code"] for r in rows}
    for fut in as_completed(futs):
        code = futs[fut]
        try:
            m = fut.result(); metas[code] = m
            print(code, m["scene"], m["speaker"], m["dur_s"], "resume" if m["resumed_raw"] else "tts", flush=True)
        except Exception as e:
            errors.append({"code": code, "error": str(e)})
            print(code, "FAIL", e, flush=True)

ordered = [metas[r["code"]] for r in rows if r["code"] in metas]
total = round(sum(m["dur_s"] for m in ordered), 3)
print(f"DONE {len(ordered)}/{len(rows)} total_voice_s={total} errors={len(errors)}")

if start == 74 and end == 145:
    meta = dict(work="Lão Hạc bản 15 phút", part=2, code_range="VO-074..VO-145",
        vo_count=len(ordered), vo_expected=72,
        words=sum(m["words"] for m in ordered), chars=sum(m["chars"] for m in ordered),
        total_voice_dur_s=total,
        note="Chi giong tung cau, chua khoang lang/nhac, chua ghep MP3 cuoi. "
             "Pipeline nhu giong-toan-tap/build_giong_toan_tap.py; chuan hoa tung dong -18 LUFS.",
        errors=errors, lines=ordered)
    (ROOT / "timing-part2.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
sys.exit(1 if errors else 0)
