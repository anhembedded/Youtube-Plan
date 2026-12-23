#!/usr/bin/env python3
"""v4 fix v3 giat/cat duoi cau:
- KHONG cat cau thanh 3 doan pitch nhu v3 (cat giua chu -> giat).
- Dung lai raw3 TTS nguyen ven, rubberband 1 lan lien tuc ca cau,
  pitch trung binh va giam bien do 40% cho muot.
- KHONG got duoi cau (v3 silenceremove cuoi -42dB cat am cuoi);
  chi go lang dau, fade-in 20ms / fade-out 120ms o duoi lang.
- Cau cuoi pad 1.0s lang de khong bi cat khi phat."""
import subprocess, pathlib, json, sys
ROOT = pathlib.Path.home() / "workspace/your_files/Lao-Hac/giong-cam-xuc-mau"
RAW = ROOT / "raw3"; CL = ROOT / "clause4"; CL.mkdir(exist_ok=True)
amap = json.loads((ROOT / "acting-map-v3.json").read_text(encoding="utf-8"))
def run(c, **k): subprocess.run(c, check=True, **k)
def dur(p): return float(subprocess.check_output(
    ["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(p)]))
metas = {}
for r in amap:
    i = r["i"]; mp3 = RAW / f"C{i:02d}.mp3"; wav = CL / f"C{i:02d}.wav"
    mid = (r["pitch_start"] + r["pitch_end"]) / 2
    pitch = 1 + (mid - 1) * 0.6            # giam bien do, 1 pitch lien tuc
    tempo = 1 + (r["tempo"] - 1) * 0.7
    pause = 1.0 if i == len(amap) else r["pause"]
    af = (f"aresample=48000,"
          f"silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.02,"
          f"rubberband=pitch={pitch:.3f}:tempo={tempo:.3f},"
          f"adeclick,afade=t=in:st=0:d=0.02,"
          f"areverse,afade=t=in:st=0:d=0.12,areverse,"
          f"volume={r['gain']}dB,apad=pad_dur={pause},aresample=48000")
    run(["ffmpeg","-y","-v","error","-i",str(mp3),"-af",af,"-ar","48000","-ac","1",str(wav)])
    metas[i] = round(dur(wav), 3); print(i, metas[i], f"pitch={pitch:.3f}", flush=True)
lst = ROOT / "concat-v4.txt"
lst.write_text("".join(f"file '{CL}/C{i:02d}.wav'\n" for i in range(1, len(amap)+1)))
joined = ROOT / "mau-joined-v4.wav"
run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",str(lst),
     "-af","alimiter=limit=0.85:attack=5:release=50:level=false,adeclick,aresample=48000",
     "-ar","48000","-ac","1",str(joined)])
out = ROOT / "Lao-Hac-mau-giong-cam-xuc-luyen-lay-v4-sua-giat.mp3"
# gain co dinh + limiter nhe (loudnorm 2 vong o v3 khong dat -14, tranh bom hut)
run(["ffmpeg","-y","-v","error","-i",str(joined),"-af",
     "volume=8.5dB,alimiter=limit=0.89:attack=5:release=50:level=false,aresample=48000",
     "-codec:a","libmp3lame","-b:a","192k",str(out)])
print("DONE", out, round(dur(out),2), "s clauses", len(amap))
