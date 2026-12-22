#!/usr/bin/env python3
"""Agent 3 Lao Hac: 229 VO + MP3 toan tap (chi giong). Pipeline test v4:
 /opt/hatch/bin/tts vi, giong ghim tung vai, CAPS nhan tu khoa vao TTS,
 speed/pitch theo the bieu cam tung dong, adeclick/fade, chuan hoa tung
 dong -18 LUFS, tempo nhe theo nhip v4 (hai 18.5, bi ~17-17.5 ky tu/s),
 ghep khoang lang theo canh/nguoi noi, loudnorm 2-pass -14 LUFS/-1 dBTP.
Resume: raw/VO-xxx.mp3 da co thi khong goi TTS lai.
"""
import subprocess, pathlib, json, re, csv, hashlib
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path.home() / "workspace/your_files/Lao-Hac"
OUT = ROOT / "giong-toan-tap"; RAW = OUT / "raw"; VO = OUT / "vo"
RAW.mkdir(parents=True, exist_ok=True); VO.mkdir(parents=True, exist_ok=True)
LOG1 = ROOT / "agent-log/01-script-rule-check.md"

# Giong ghim: Ong giao + lao Hac = dung test v4 da duyet.
# Vai chua co mau chon tu /opt/hatch/bin/tts voices (ten that):
#  Vo ong giao: avocado_v2:myrtle "Homespun Basket" F Kindly/Thin
#  Binh Tu:     avocado_v2:hubert "Loud Gravel" M Raspy
#  Hang xom:    avocado_v2:ronan  "Fluid Hammock" M Casual
VOICE = {
 "Ông giáo (dẫn)": ("avocado_v2:vd2_smoky_teacup", "vd2_smoky_teacup (test v4 nguoi dan)"),
 "Ông giáo":       ("avocado_v2:vd2_smoky_teacup", "vd2_smoky_teacup (cung giong dan, thanh dieu thoai)"),
 "Lão Hạc":        ("avocado_v2:magnus", "Boomy Mountain (test v4 lao Hac)"),
 "Vợ ông giáo":    ("avocado_v2:myrtle", "Homespun Basket"),
 "Binh Tư":        ("avocado_v2:hubert", "Loud Gravel"),
 "Hàng xóm":       ("avocado_v2:ronan", "Fluid Hammock"),
}
# the bieu cam -> (speed, pitch, gain_db, target chars/sec)
EXPR = {
 "hook giật ngay giây đầu, hài duyên tự trào, nhấn CẬU Vàng / 4/5": (142,1.14,5,18.8),
 "dẫn hài duyên meme GenZ, luyến láy, nhấn từ meme / 3/5": (140,1.12,5,18.5),
 "dẫn hài duyên nhưng chùng dần / 3/5": (136,1.05,5,18.0),
 "hài mỏng dần, báo trước chia tay, chậm lại cuối cảnh / 2-3/5": (132,1.02,5,17.8),
 "hài tắt dần, xịt keo rồi trầm / 3→2/5": (132,1.00,5,17.6),
 "tự trào nhạt chính mình, không đùa trên nỗi đau / 2/5": (130,0.98,5,17.5),
 "buồn, trầm, câu ngắn, khoảng lặng / 2/5": (128,0.96,5,17.3),
 "trang trọng, buồn sâu, chậm, lặng giữa câu, KHÔNG meme / 2/5": (126,0.94,5,17.0),
 "ấm, buồn, mời khán giả bình luận/theo dõi / 2-3/5": (130,1.00,5,17.5),
 "rất nhẹ, cảm ơn, để lặng cuối / 1-2/5": (124,0.95,5,16.8),
 "thân tình hàng xóm, tò mò nhẹ / 3/5": (138,1.06,5,18.2),
 "áy náy, vụng về an ủi, trầm / 2-3/5": (132,0.99,5,17.5),
 "hiền, ấm áp, thủ thỉ với cậu Vàng / 3/5": (138,0.92,5,18.2),
 "dặn dò nghẹn nhẹ, cố giữ giọng thường / 3/5": (132,0.90,6,17.6),
 "yếu, cam chịu, tự trọng, cười gượng / 2/5": (128,0.88,6,17.3),
 "trang trọng, chậm rãi, dặn dò chu toàn / 3/5": (126,0.87,6,17.0),
 "nghẹn khóc nức nở, đứt quãng / 4/5": (126,0.86,6,17.2),
 "khép nép, cố tỏ ra bình thường / 2-3/5": (130,0.90,6,17.5),
 "thực tế, cau nhẹ vì nhà túng / 3/5": (138,1.02,5,18.0),
 "nghi ngờ, dò hỏi / 3/5": (134,0.97,5,17.8),
 "khóc, ân hận / 4/5": (126,0.90,6,17.0),
 "phàn nàn rồi nể cậu Vàng / 3/5": (138,1.03,5,18.2),
}
# Tu/cum nhan vao TTS (CAPS = luyen lay nhan/ngan tu khoa, nhu v4 *...*)
EMPH = ["check var","CẬU Vàng","cậu Vàng","vibe chủ tịch","hộ khẩu tình cảm",
 "nghèo bền vững","ví mỏng","ý kiến thì dày","hệ thống an sinh","thiếu gia",
 "ông chủ đích thực","chia cổ phần","cổ đông bốn chân","cổ tức","không đồng",
 "một trăm phần trăm","đáng yêu","vòng lặp chăm sóc","nhân sự","giám đốc tài chính",
 "chốt sổ","bài toán","load được","check-in","nhân viên bảo vệ","quét thẻ ra vào",
 "hồ sơ của cậu Vàng","trả lời tin nhắn","spa hạng sang","chill","thả tim",
 "phát trực tiếp","kịch bản dài hơn cả phim bộ","nhóm hóng biến","gắn cho họ cái nhãn gàn",
 "dán nhãn","trừ điểm","cắt giảm biên chế","xịt keo toàn tập","tắt nguồn",
 "kế toán bất đắc dĩ","môi giới bất động sản","mất giá","bấm nút từ chối",
 "tư vấn không mất phí","cờ xanh di động","idol","flex","vibe","sòng phẳng",
 "vị thế trong nhà","hai miệng ăn","hai suất","mất một đứa con","tin tôi lắm",
 "tưởng được đi chơi","không nỡ","có lỗi","lời hứa","mảnh vườn","tiền của con",
 "của con tôi","giữ hộ","đường về của con","bán vườn","không bán","ăn hết tiền",
 "còn nguyên","không phải phiền đến ai","sân nhà trống","bát ăn trống",
 "chỗ nằm trống","ngọn đèn tắt sớm","cửa đóng","sân vắng","gói bột đắng",
 "lời hứa còn nguyên","không nỡ bỏ","thắt lòng"]
EMPH_RE = re.compile("|".join(re.escape(e) for e in sorted(EMPH, key=len, reverse=True)), re.I)

def tts_text(text, scene):
    # chi nhan cum khoa; canh bi >=45 chi nhan cum bi (danh sach tu loc theo canh)
    def up(m):
        s = m.group(0)
        if scene >= 45 and s.lower() not in ("lời hứa","mảnh vườn","tiền của con","của con tôi","giữ hộ","còn nguyên","sân vắng","cửa đóng","ngọn đèn tắt sớm","chỗ nằm trống","bát ăn trống","gói bột đắng","lời hứa còn nguyên","không nỡ bỏ","thắt lòng"):
            return s
        return s.upper()
    return re.sub(r"\s+", " ", EMPH_RE.sub(up, text)).strip()

rows = []
for line in LOG1.read_text(encoding="utf-8").splitlines():
    m = re.match(r"\| (VO-\d+) \| (\d+) \| ([^|]+) \| ([^|]+) \| (.+) \|", line.strip())
    if m:
        code, scene, speaker, expr, text = [g.strip() for g in m.groups()]
        rows.append(dict(code=code, scene=int(scene), speaker=speaker, expr=expr, text=text))
assert len(rows) == 229 and rows[0]["code"] == "VO-001" and rows[-1]["code"] == "VO-229", len(rows)
assert all(r["speaker"] in VOICE and r["expr"] in EXPR and r["text"] for r in rows), \
    [(r["code"], r["speaker"], r["expr"]) for r in rows if r["speaker"] not in VOICE or r["expr"] not in EXPR]

def run(c, **k): subprocess.run(c, check=True, **k)
def dur_of(p):
    return float(subprocess.check_output(["ffprobe","-v","error","-show_entries",
        "format=duration","-of","csv=p=0",str(p)]))

def build_one(r):
    voice, voice_name = VOICE[r["speaker"]]
    speed, pitch, gain, cps = EXPR[r["expr"]]
    tts = tts_text(r["text"], r["scene"])
    mp3 = RAW / f"{r['code']}.mp3"; wav = VO / f"{r['code']}.wav"
    if not (mp3.exists() and mp3.stat().st_size > 3000):
        last = ""
        for _ in range(3):
            p = subprocess.run(["/opt/hatch/bin/tts","speak","--language","vi",
                "--voice",voice,"--speed",str(speed),"--output",str(mp3),
                "--text-stdin"], input=tts, text=True, capture_output=True, timeout=180)
            last = (p.stderr or p.stdout)[-300:]
            if p.returncode == 0 and mp3.exists() and mp3.stat().st_size > 3000: break
        else:
            raise RuntimeError(f"{r['code']} TTS fail: {last}")
    trim = ("silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.03,"
            "areverse,silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.05,areverse,")
    filt = (f"aresample=48000,{trim}adeclick,afade=t=in:st=0:d=0.035,"
            f"rubberband=pitch={pitch},"
            f"acompressor=threshold=-16dB:ratio=4:attack=3:release=90,volume={gain}dB,adeclick")
    run(["ffmpeg","-y","-v","error","-i",str(mp3),"-af",filt,"-ar","48000","-ac","1",str(wav)])
    # chuan hoa tung dong -18 LUFS (2 vong nhu v4), limiter chong vo
    for _ in range(2):
        meas = subprocess.run(["ffmpeg","-i",str(wav),"-af",
            "loudnorm=I=-18:TP=-6:LRA=11:print_format=json","-f","null","-"],
            capture_output=True, text=True).stderr
        mj = json.loads(meas[meas.rindex("{"):meas.rindex("}")+1])
        ii = float(mj["input_i"])
        if ii == float("-inf") or ii < -60: break
        tmp = VO / f"{r['code']}-norm.wav"
        run(["ffmpeg","-y","-v","error","-i",str(wav),"-af",
             f"volume={-18-ii:.2f}dB,alimiter=limit=0.5:attack=5:release=50:level=false,adeclick,aresample=48000",
             "-ar","48000","-ac","1",str(tmp)])
        tmp.replace(wav)
    # tempo nhe ve nhip v4 (clamp 0.85-1.20, khong keo cham ca cau de gia cam xuc)
    dur = dur_of(wav); target = len(r["text"]) / cps
    factor = max(0.85, min(1.20, dur / target))
    if abs(factor - 1) > 0.02:
        tmp = VO / f"{r['code']}-tempo.wav"
        run(["ffmpeg","-y","-v","error","-i",str(wav),"-af",
             f"rubberband=tempo={factor:.4f},adeclick,aresample=48000",
             "-ar","48000","-ac","1",str(tmp)])
        tmp.replace(wav); dur = dur_of(wav)
    tmp = VO / f"{r['code']}-fo.wav"
    run(["ffmpeg","-y","-v","error","-i",str(wav),"-af",
         "areverse,afade=t=in:st=0:d=0.03,areverse,adeclick",
         "-ar","48000","-ac","1",str(tmp)])
    tmp.replace(wav); dur = dur_of(wav)
    return {**r, "voice": voice, "voice_name": voice_name, "speed": speed,
            "pitch": pitch, "gain_db": gain, "target_cps": cps,
            "tts_text": tts, "dur_s": round(dur,3),
            "chars": len(r["text"]), "words": len(r["text"].split()),
            "chars_per_sec": round(len(r["text"])/dur,2),
            "file": f"vo/{r['code']}.wav", "raw_file": f"raw/{r['code']}.mp3",
            "sha256_wav": hashlib.sha256(wav.read_bytes()).hexdigest()}

with ThreadPoolExecutor(max_workers=5) as ex:
    metas = list(ex.map(build_one, rows))
for i, m in enumerate(metas):
    print(m["code"], m["scene"], m["speaker"], m["dur_s"], flush=True)

# khoang lang: cung canh cung nguoi 0.28 / doi nguoi 0.38 / doi canh 0.65 (bi>=45: 0.80) / cuoi 1.0
t = 0.0
for i, m in enumerate(metas):
    m["onset_s"] = round(t, 3)
    if i == len(metas) - 1: gap = 1.0
    elif metas[i+1]["scene"] != m["scene"]: gap = 0.80 if metas[i+1]["scene"] >= 45 else 0.65
    elif metas[i+1]["speaker"] != m["speaker"]: gap = 0.38
    else: gap = 0.28
    m["gap_after_s"] = gap; t += m["dur_s"] + gap
TOTAL = round(t, 3)

lst = OUT / "concat.txt"
with open(lst, "w") as f:
    for i, m in enumerate(metas):
        f.write(f"file '{VO/(m['code']+'.wav')}'\n")
        sil = OUT / f"sil-{m['gap_after_s']}.wav"
        if not sil.exists():
            run(["ffmpeg","-y","-v","error","-f","lavfi","-i",
                 "anullsrc=r=48000:cl=mono","-t",str(m["gap_after_s"]),str(sil)])
        f.write(f"file '{sil}'\n")
joined = OUT / "joined-voice-only.wav"
run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",str(lst),
     "-ar","48000","-ac","1",str(joined)])

def loudnorm_measure(path):
    r = subprocess.run(["ffmpeg","-i",str(path),"-af",
        "loudnorm=I=-14:TP=-1:LRA=11:print_format=json","-f","null","-"],
        capture_output=True, text=True)
    return json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S).group(0))

meas = loudnorm_measure(joined)
# loudnorm linear=true cho -14.44 LUFS/TP -3.99 (khong dat TP~-1) nen chuan hoa
# bang gain thang + limiter -1dB, lap do tren MP3 cuoi toi khi |I+14|<0.08
# (ban chot 2026-12-23: gain +5.43dB tu joined -19.46 LUFS -> MP3 -14.03/-1.01)
gain = -14 - float(meas['input_i'])
filt = f"volume={gain:.2f}dB,alimiter=limit=0.891:attack=5:release=50:level=false,adeclick,aresample=48000"
mp3_out = OUT / "Lao-Hac-giong-toan-tap.mp3"
run(["ffmpeg","-y","-v","error","-i",str(joined),"-af",filt,
     "-ar","48000","-ac","2","-c:a","libmp3lame","-b:a","192k",
     "-metadata","title=Lão Hạc (Nam Cao) — giọng toàn tập (chưa nhạc/video)",
     "-metadata","artist=Truyện Thế Giới", str(mp3_out)])
final_meas = loudnorm_measure(mp3_out)
meta = dict(work="Lão Hạc", author="Nam Cao", scenes=64, vo_count=len(metas),
    words=sum(m["words"] for m in metas), chars=sum(m["chars"] for m in metas),
    duration_s=round(dur_of(mp3_out),3), planned_total_s=TOTAL,
    integrated_lufs=float(final_meas["input_i"]), true_peak_dbtp=float(final_meas["input_tp"]),
    lra=float(final_meas["input_lra"]), size_bytes=mp3_out.stat().st_size,
    sha256_mp3=hashlib.sha256(mp3_out.read_bytes()).hexdigest(),
    voices={k: {"voice": v[0], "name": v[1]} for k, v in VOICE.items()},
    note="Chi giong, chua nhac/video. Chua QC nghe tai nguoi; owner nghe duyet MP3 truoc khi ghep video.",
    lines=metas)
(OUT / "timing.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
with open(OUT / "timing.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["code","scene","speaker","expression","voice","speed","pitch","dur_s","onset_s","gap_after_s","chars","chars_per_sec","text"])
    for m in metas:
        w.writerow([m["code"],m["scene"],m["speaker"],m["expr"],m["voice"],m["speed"],m["pitch"],
                    m["dur_s"],m["onset_s"],m["gap_after_s"],m["chars"],m["chars_per_sec"],m["text"]])
print("TOTAL", TOTAL, "MP3", meta["duration_s"], meta["integrated_lufs"], "LUFS",
      meta["true_peak_dbtp"], "dBTP", meta["size_bytes"], "bytes")
