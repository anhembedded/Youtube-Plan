#!/usr/bin/env python3
import json, subprocess, pathlib, concurrent.futures, re
ROOT=pathlib.Path.home()/"workspace/your_files/Lao-Hac"
JA=ROOT/"ban-nhat"; RAW=JA/"raw"; VO=JA/"vo"
RAW.mkdir(exist_ok=True); VO.mkdir(exist_ok=True)
lines=json.loads((JA/"lines-ja.json").read_text(encoding="utf-8"))
VOICES={"Ông giáo (dẫn)":"avocado_v2:vd5755_ja_jp_9691eb03","Ông giáo":"avocado_v2:vd5755_ja_jp_9691eb03",
"Ông giáo (dẫn, trên nhạc)":"avocado_v2:vd5755_ja_jp_9691eb03","Ông giáo (dẫn, rất nhẹ)":"avocado_v2:vd5755_ja_jp_9691eb03",
"Lão Hạc":"avocado_v2:vd7427_ja_jp_f8f1baac","Vợ ông giáo":"avocado_v2:vdc_6534_ja_jp_4a86a6a2",
"Binh Tư":"avocado_v2:vd4439_ja_jp_2545cc3e","Hàng xóm":"avocado_v2:vdc_12430_ja_jp_ecf34062"}
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(p)]))
def build(i,r):
    mp3=RAW/f"{i:03d}.mp3"; wav=VO/f"{i:03d}.wav"
    scene=r["scene"]; sn=scene if isinstance(scene,int) else 27
    speed=96 if sn>=45 else (98 if r["speaker_vi"]=="Lão Hạc" else 106)
    if not (mp3.exists() and mp3.stat().st_size>3000):
        for _ in range(3):
            p=subprocess.run(["/opt/hatch/bin/tts","speak","--language","ja","--voice",VOICES[r["speaker_vi"]],
                "--speed",str(speed),"--output",str(mp3),"--text-stdin"],input=r["text_ja"],text=True,capture_output=True,timeout=180)
            if p.returncode==0 and mp3.exists() and mp3.stat().st_size>3000: break
        else: raise RuntimeError(f"{i} {p.stderr[-200:]}")
    # trim silence, fade, pad pause
    pause=0.55 if sn>=45 else 0.35
    subprocess.run(["ffmpeg","-y","-v","error","-i",str(mp3),"-af",
      f"aresample=48000,silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.05,areverse,adeclick,afade=t=in:st=0:d=0.03,apad=pad_dur={pause}",
      "-ar","48000","-ac","1",str(wav)],check=True)
    return i,dur(wav)
with concurrent.futures.ThreadPoolExecutor(8) as ex:
    res=dict(ex.map(lambda a: build(*a), enumerate(lines)))
# concat with show music ducked under show line: build plain concat first, timing
timing=[]; t=0
for i,r in enumerate(lines):
    d=res[i]; timing.append({**r,"idx":i,"start":round(t,3),"end":round(t+d,3),"dur":round(d,3)}); t+=d
(JA/"timing-ja.json").write_text(json.dumps(timing,ensure_ascii=False,indent=1),encoding="utf-8")
lst=JA/"concat.txt"; lst.write_text("".join(f"file '{VO}/{i:03d}.wav'\n" for i in range(len(lines))))
subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",str(lst),
 "-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ar","48000","-ac","2",str(JA/"Lao-Hac-giong-Nhat.mp3")],check=True)
print("lines",len(lines),"dur",round(t,2))
