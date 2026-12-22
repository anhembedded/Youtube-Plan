#!/usr/bin/env python3
"""Mau giong Lao Hac 30s: nguoi dan + Lao Hac.
Pipeline theo Lam-Di: full-v1/build_voice.py + giong-mau/build_giong_mau.py
- /opt/hatch/bin/tts speak --language vi, moi vai 1 giong co dinh
- the bieu cam vao TTS: *nhan* -> CAPS, ... ngat/ngap ngung (luyen lay)
- speed/pitch/gain rieng tung dong; nguoi dan KHONG vibrato (chot v10/v11),
  Lao Hac cung khong vibrato gia cam xuc - gia/yeu bang pitch thap + nhip ngat
- cat lang thua, adeclick/fade 2 dau, chuan hoa tung dong ~-18 LUFS,
  ghep + loudnorm 2-pass ve -14 LUFS / TP -1 dBTP, do lai cuoi.
"""
import subprocess, pathlib, json, re, os
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path.home() / "workspace/your_files/Lao-Hac"
RAW = ROOT / "raw-giong"; RAW.mkdir(parents=True, exist_ok=True)

VOICE = {
    "nguoi-dan": "avocado_v2:vd2_smoky_teacup",  # chot Lam Di v10/v11: nam tram deadpan
    "lao-hac":   "avocado_v2:magnus",            # tram (Cha Huyen Lam Di), ha pitch -> gia yeu
}
# (role, tag, speed, pitch, gain_dB, text)  -- tranh tu nhay cam, dung tu dong nghia
LINES = [
    ("nguoi-dan", "hook-giat-nhanh", 142, 1.07, 5,
     "Một ông lão nghèo, một con chó già, và một lời hứa với đứa con xa quê. Chuyện tưởng nhỏ... mà càng nghe, càng *thắt lòng*!"),
    ("lao-hac", "am-ap-voi-cau-vang", 112, 0.90, 5,
     "Cậu Vàng ơi, mày ăn đi con. Tao già rồi, nhịn một bữa cũng được. Mày khỏe... mày còn đợi con tao về với tao."),
    ("nguoi-dan", "tram-cham-biem-nhe", 134, 1.04, 5,
     "Ông nhịn ăn, dành từng đồng giữ mái nhà cho con. Nhưng cơn đói năm ấy... cứ gõ cửa, *không chịu đi*."),
    ("lao-hac", "nghen-ngap-ngung", 104, 0.87, 6,
     "Tôi... tôi không nỡ đâu, ông giáo ạ. Nó theo tôi bao năm rồi... Bán nó đi, tôi *có lỗi* với nó lắm."),
    ("nguoi-dan", "hoi-treo-cuoi", 136, 1.05, 5,
     "Nghe hết chuyện này, bạn sẽ hiểu: có những lời hứa, nghèo đến mấy... người ta cũng *không nỡ bỏ*."),
]

def tts_text(t):
    t = re.sub(r"\*([^*]+)\*", lambda m: m.group(1).upper(), t)
    return re.sub(r"\s+", " ", t).strip()

def run(c, **k): subprocess.run(c, check=True, **k)
def dur_of(p):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(p)]))

def build_one(job):
    i, (role, tag, speed, pitch, gain, text) = job
    mp3 = RAW / f"{i+1:02d}-{role}-{tag}.mp3"
    wav = RAW / f"{i+1:02d}-{role}-{tag}.wav"
    tts = tts_text(text)
    for attempt in range(3):
        r = subprocess.run(["/opt/hatch/bin/tts", "speak", "--language", "vi",
                            "--voice", VOICE[role], "--speed", str(speed),
                            "--output", str(mp3), "--text-stdin"],
                           input=tts, text=True, capture_output=True, timeout=180)
        if r.returncode == 0 and mp3.exists() and mp3.stat().st_size > 3000:
            break
    else:
        raise RuntimeError(f"line{i+1} TTS fail: {(r.stderr or r.stdout)[-300:]}")
    trim = ("silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.03,"
            "areverse,silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.05,areverse,")
    filt = (f"aresample=48000,{trim}adeclick,afade=t=in:st=0:d=0.035,"
            f"rubberband=pitch={pitch},"
            f"acompressor=threshold=-16dB:ratio=4:attack=3:release=90,volume={gain}dB,adeclick")
    run(["ffmpeg", "-y", "-v", "error", "-i", str(mp3), "-af", filt,
         "-ar", "48000", "-ac", "1", str(wav)])
    # chuan hoa am luong tung dong ~-18 LUFS (2 vong, nhu full-v1)
    for _ in range(2):
        meas = subprocess.run(["ffmpeg", "-i", str(wav), "-af",
                               "loudnorm=I=-18:TP=-6:LRA=11:print_format=json",
                               "-f", "null", "-"], capture_output=True, text=True).stderr
        mj = json.loads(meas[meas.rindex("{"):meas.rindex("}") + 1])
        ii = float(mj["input_i"])
        if ii == float("-inf") or ii < -60: break
        tmp = RAW / f"{i+1:02d}-norm.wav"
        run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-af",
             f"volume={-18-ii:.2f}dB,alimiter=limit=0.5:attack=5:release=50:level=false,adeclick,aresample=48000",
             "-ar", "48000", "-ac", "1", str(tmp)])
        tmp.replace(wav)
    tmp = RAW / f"{i+1:02d}-fo.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-af",
         "areverse,afade=t=in:st=0:d=0.03,areverse,adeclick",
         "-ar", "48000", "-ac", "1", str(tmp)])
    tmp.replace(wav)
    return dict(idx=i+1, role=role, tag=tag, voice=VOICE[role], speed=speed,
                pitch=pitch, gain_db=gain, text=text, tts_text=tts,
                dur_s=round(dur_of(wav), 2), file=wav.name)

with ThreadPoolExecutor(max_workers=4) as ex:
    metas = list(ex.map(build_one, enumerate(LINES)))
for m in metas: print(m["idx"], m["role"], m["tag"], m["dur_s"], "s")

# ghep: dong + 0.35s lang giua dong
silence = RAW / "silence035.wav"
run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
     "anullsrc=r=48000:cl=mono", "-t", "0.35", str(silence)])
lst = ROOT / ".mau-giong.txt"
with open(lst, "w") as f:
    for i, m in enumerate(metas):
        if i: f.write(f"file '{silence}'\n")
        f.write(f"file '{RAW/m['file']}'\n")
joined = RAW / "joined.wav"
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
     "-i", str(lst), "-ar", "48000", "-ac", "1", str(joined)])
lst.unlink()

def loudnorm_measure(path):
    r = subprocess.run(["ffmpeg", "-i", str(path), "-af",
                        "loudnorm=I=-14:TP=-1:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True)
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S)
    return json.loads(m.group(0))

meas = loudnorm_measure(joined)
out_wav = ROOT / "mau-giong.wav"; out_mp3 = ROOT / "mau-giong.mp3"
filt = (f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={meas['input_i']}:measured_TP={meas['input_tp']}:"
        f"measured_LRA={meas['input_lra']}:measured_thresh={meas['input_thresh']}:"
        f"offset={meas['target_offset']}:linear=true")
run(["ffmpeg", "-y", "-v", "error", "-i", str(joined), "-af", filt,
     "-ar", "48000", "-ac", "1", str(out_wav)])
run(["ffmpeg", "-y", "-v", "error", "-i", str(out_wav),
     "-codec:a", "libmp3lame", "-b:a", "192k", str(out_mp3)])

final = loudnorm_measure(out_mp3)  # do tren chinh mp3 giao
meta = dict(file="mau-giong.mp3", duration_s=round(dur_of(out_mp3), 2),
            integrated_lufs=float(final["input_i"]),
            true_peak_dbtp=float(final["input_tp"]),
            lra=float(final["input_lra"]),
            size_bytes=out_mp3.stat().st_size, lines=metas,
            note="Chua QC nghe bang tai nguoi; cho chu kenh duyet mau truoc khi nhan toan tap.")
(ROOT / "mau-giong-meta.json").write_text(
    json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
print("FINAL", meta["duration_s"], "s", meta["integrated_lufs"], "LUFS TP",
      meta["true_peak_dbtp"], "dBTP LRA", meta["lra"], meta["size_bytes"], "bytes")
