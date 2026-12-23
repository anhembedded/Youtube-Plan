#!/usr/bin/env python3
"""Mau giong v3: tach menh de nho hon, viet lai chu cho TTS dien
(cau cam than/ngat/cuoi trong giong), be cao do len-xuong trong tung cau
(3 doan pitch noi suy) thay vi pitch co dinh nhu v2."""
import subprocess, pathlib, json, sys
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = pathlib.Path.home() / "workspace/your_files/Lao-Hac/giong-cam-xuc-mau"
RAW = ROOT / "raw3"; CL = ROOT / "clause3"
RAW.mkdir(exist_ok=True); CL.mkdir(exist_ok=True)
OG = "avocado_v2:vd2_smoky_teacup"   # Ong giao (khoa)
LH = "avocado_v2:magnus"             # Lao Hac (khoa)
# text, voice, speed, pitch_start, pitch_end, tempo, pause_after, gain, note
C = [
 ("Một ông lão... bán con chó của mình.", OG,112,0.94,0.90,0.97,0.35,-1,"tram roi"),
 ("Rồi khóc! Khóc như mất một đứa con.", OG,110,0.98,0.88,0.94,0.55,0.5,"nghen buc"),
 ("Mà khoan!", OG,128,1.10,1.16,0.95,0.30,2,"bat hai"),
 ("Gọi là con chó thì... sai! Sai bét!", OG,122,1.06,1.18,0.90,0.35,2.5,"punch len"),
 ("Ở nhà lão, nó là... CẬU Vàng!", OG,118,1.08,1.20,0.88,0.40,2.5,"keo nhan"),
 ("Danh xưng sang chảnh như... thiếu gia bốn chân vậy đó!", OG,124,1.10,1.04,0.92,0.50,1.5,"punch cuoi roi"),
 ("Hồi đó, tôi từng cười lão. Hì!", OG,120,1.02,0.96,0.95,0.35,0,"tu trao cuoi"),
 ("Giờ thì... chỉ muốn tự check var chính mình thôi!", OG,126,1.04,1.16,0.92,0.75,2,"punch meme len"),
 ("Lão Hạc sống một mình, với một thành viên nữa trong hộ khẩu tình cảm.", OG,124,1.02,1.06,0.98,0.35,0.5,"dan nhanh"),
 ("Là ai? Cậu Vàng chứ ai!", OG,122,1.12,1.18,0.92,0.35,2,"hoi dap hai"),
 ("Vâng... CẬU! Nghe rõ chưa?", OG,116,1.14,1.10,0.88,0.40,2.5,"nhan manh"),
 ("Nghe như thiếu gia nhà có của, chỉ còn thiếu... xe kéo riêng!", OG,126,1.06,1.14,0.94,0.40,1.5,"punch"),
 ("Cậu ngồi thẳng lưng. Vibe ông chủ... đích thực!", OG,124,1.08,1.18,0.92,0.75,2,"punch len"),
 ("Này, cậu Vàng... ăn đi cậu.", LH,106,0.90,0.86,0.95,0.40,-0.5,"thu thi am"),
 ("Hôm nay có ít cá kho. Cậu ăn phần đầu cá này nhé... ngon lắm đấy!", LH,112,0.92,0.98,0.96,0.40,0.5,"nang niu len cuoi"),
 ("Ăn từ từ thôi, không ai tranh của cậu đâu.", LH,106,0.90,0.88,0.95,0.35,-0.5,"hien cham"),
 ("Nhà mình hai miệng ăn: cậu một suất, tôi một suất.", LH,114,0.93,0.96,0.98,0.35,0.5,"dem suat"),
 ("Rõ ràng chưa? Sòng phẳng!", LH,112,0.96,1.04,0.90,0.55,2,"hai hien len"),
 ("Chia suất như chia cổ phần công ty ấy!", OG,128,1.06,1.12,0.98,0.30,1,"setup nhanh"),
 ("Cổ đông bốn chân thì chỉ góp... sự đáng yêu.", OG,120,1.08,1.02,0.94,0.35,1,"keo roi"),
 ("Còn cổ tức? Nhận đều... mỗi bữa!", OG,122,1.12,1.20,0.90,0.75,2.5,"punch len manh"),
 ("Hồi ấy, tôi cũng nghèo. Nghèo... bền vững luôn!", OG,120,1.00,1.08,0.94,0.40,1,"tu trao"),
 ("Lương tháng nào cũng co kéo, như cái chăn mùa lạnh, kéo đầu này hụt đầu kia.", OG,126,1.04,0.98,0.98,0.35,0.5,"dan nhanh roi"),
 ("Vậy mà tôi vẫn ngồi đánh giá nhà hàng xóm:", OG,122,1.02,1.08,0.96,0.45,0.5,"ngat truoc punch"),
 ("Ví thì mỏng... mà ý kiến thì dày!", OG,118,1.10,1.20,0.90,0.85,2.5,"punch doi"),
 ("Một người như thế ấy...", OG,104,0.92,0.86,0.94,0.55,-1.5,"bi nghen roi"),
 ("Một người như thế ấy!", OG,112,1.00,1.10,0.94,0.50,2,"buc xuc len"),
 ("Cả đời giữ vườn, giữ tiền cho con. Thương một con chó như thương con. Ra đi, cũng không muốn phiền ai.", OG,112,0.95,0.90,0.96,0.55,-0.5,"don nen roi"),
 ("Vậy mà chúng tôi... gọi lão là gàn.", OG,104,0.90,0.84,0.92,0.30,-2,"an han roi sau"),
]

def run(c, **k): subprocess.run(c, check=True, **k)
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(p)]))

def build(idx, row):
    text, voice, speed, p0, p1, tempo, pause, gain, note = row
    mp3 = RAW / f"C{idx:02d}.mp3"; wav = CL / f"C{idx:02d}.wav"
    if not (mp3.exists() and mp3.stat().st_size > 3000):
        for _ in range(3):
            p = subprocess.run(["/opt/hatch/bin/tts","speak","--language","vi","--voice",voice,
                "--speed",str(speed),"--output",str(mp3),"--text-stdin"],
                input=text, text=True, capture_output=True, timeout=180)
            if p.returncode == 0 and mp3.exists() and mp3.stat().st_size > 3000: break
        else: raise RuntimeError(f"C{idx} TTS fail {(p.stderr or p.stdout)[-200:]}")
    base = CL / f"C{idx:02d}-base.wav"
    trim = ("silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.03,"
            "areverse,silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.05,areverse,")
    run(["ffmpeg","-y","-v","error","-i",str(mp3),"-af",
         f"aresample=48000,{trim}adeclick,afade=t=in:st=0:d=0.03", "-ar","48000","-ac","1",str(base)])
    d = dur(base); seg = d/3
    parts = []
    for s in range(3):
        pitch = p0 + (p1-p0)*(s/2)
        part = CL / f"C{idx:02d}-p{s}.wav"; parts.append(part)
        run(["ffmpeg","-y","-v","error","-i",str(base),"-ss",f"{seg*s:.3f}","-t",f"{seg+0.06:.3f}",
             "-af",f"rubberband=pitch={pitch:.3f}:tempo={tempo},adeclick,aresample=48000",
             "-ar","48000","-ac","1",str(part)])
    # noi 3 doan crossfade 40ms + gain + pad lang cuoi
    filt = (f"[0][1]acrossfade=d=0.04[x];[x][2]acrossfade=d=0.04,"
            f"volume={gain}dB,apad=pad_dur={pause},adeclick,aresample=48000[out]")
    run(["ffmpeg","-y","-v","error","-i",str(parts[0]),"-i",str(parts[1]),"-i",str(parts[2]),
         "-filter_complex",filt,"-map","[out]","-ar","48000","-ac","1",str(wav)])
    return idx, round(dur(wav),3)

metas, errors = {}, []
with ThreadPoolExecutor(max_workers=5) as ex:
    futs = {ex.submit(build, i+1, r): i+1 for i, r in enumerate(C)}
    for f in as_completed(futs):
        try:
            i, d = f.result(); metas[i] = d; print(i, d, flush=True)
        except Exception as e:
            errors.append(str(e)); print("FAIL", futs[f], e, flush=True)
if errors: sys.exit(1)

lst = ROOT / "concat-v3.txt"
lst.write_text("".join(f"file '{CL}/C{i:02d}.wav'\n" for i in range(1, len(C)+1)))
joined = ROOT / "mau-joined-v3.wav"
run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",str(lst),
     "-af","alimiter=limit=0.85:attack=5:release=50:level=false,adeclick,aresample=48000",
     "-ar","48000","-ac","1",str(joined)])
# loudnorm 1 vong toan mau -14 LUFS
meas = subprocess.run(["ffmpeg","-i",str(joined),"-af","loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json",
                       "-f","null","-"], capture_output=True, text=True).stderr
mj = json.loads(meas[meas.rindex("{"):meas.rindex("}")+1])
out = ROOT / "Lao-Hac-mau-giong-cam-xuc-luyen-lay-v3.mp3"
run(["ffmpeg","-y","-v","error","-i",str(joined),"-af",
     f"loudnorm=I=-14:TP=-1.2:LRA=11:measured_I={mj['input_i']}:measured_TP={mj['input_tp']}:"
     f"measured_LRA={mj['input_lra']}:measured_thresh={mj['input_thresh']}:offset={mj['target_offset']}:linear=true,aresample=48000",
     "-codec:a","libmp3lame","-b:a","192k",str(out)])
(ROOT/"acting-map-v3.json").write_text(json.dumps(
    [dict(i=i+1,text=r[0],voice=r[1],speed=r[2],pitch_start=r[3],pitch_end=r[4],
          tempo=r[5],pause=r[6],gain=r[7],note=r[8],dur_s=metas[i+1]) for i,r in enumerate(C)],
    ensure_ascii=False, indent=1), encoding="utf-8")
print("DONE", out, round(dur(out),2), "s clauses", len(C))
