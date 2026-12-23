#!/usr/bin/env python3
import json, subprocess, pathlib, textwrap
ROOT=pathlib.Path.home()/"workspace/your_files/Lao-Hac"; JA=ROOT/"ban-nhat"
timing=json.loads((JA/"timing-ja.json").read_text(encoding="utf-8"))
TL=json.loads((ROOT/"video-15-phut/timeline.json").read_text(encoding="utf-8"))
TEMPO=1.30
for r in timing: r["start"]/=TEMPO; r["end"]/=TEMPO; r["dur"]/=TEMPO
total=timing[-1]["end"]
# audio tempo + loudnorm
if not (JA/"audio-ja.m4a").exists(): subprocess.run(["ffmpeg","-y","-v","error","-i",str(JA/"Lao-Hac-giong-Nhat.mp3"),
 "-af",f"rubberband=tempo={TEMPO},loudnorm=I=-14:TP=-1.5:LRA=11","-ar","48000","-ac","2",str(JA/"audio-ja.m4a")],check=True)
# ASS upper, per speaker color, wrap JA
colors={"Ông giáo (dẫn)":"&H00FFFF","Ông giáo":"&H00FFFF","Lão Hạc":"&H7FFF00","Vợ ông giáo":"&HFF7FFF","Binh Tư":"&H7F7FFF","Hàng xóm":"&HFFFFFF"}
def ts(s):
    h=int(s//3600); m=int(s%3600//60); sec=s%60; return f"{h}:{m:02d}:{sec:05.2f}"
ass=["[Script Info]","ScriptType: v4.00+","PlayResX: 1280","PlayResY: 720","WrapStyle: 0","",
"[V4+ Styles]","Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding",
"Style: Default,Noto Sans CJK JP,40,&HFFFFFF,&HFFFFFF,&H000000,&HAA000000,-1,0,0,0,100,100,0,0,3,2,0,8,60,60,28,1","",
"[Events]","Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text"]
for r in timing:
    txt=r["text_ja"]
    # wrap ~24 chars
    wrapped="\\N".join(textwrap.wrap(txt,24,break_long_words=True,break_on_hyphens=False)[:3])
    c=colors.get(r["speaker_vi"],"&HFFFFFF")
    ass.append(f"Dialogue: 0,{ts(r['start'])},{ts(r['end'])},Default,,0,0,0,,{{\\c{c}}}{wrapped}")
(JA/"phu-de-Nhat.ass").write_text("\n".join(ass),encoding="utf-8")
# blocks: hook(1), intro, scenes 2..64 (show inside 27 block timing: show line is separate)
blocks=[]
def add(id_,img,start,end,scene=None):
    blocks.append(dict(id=id_,img=img,start=start,end=end,scene=scene))
by={}
for r in timing: by.setdefault(str(r["scene"]),[]).append(r)
add("SC01",ROOT/"canh-ngang-64/SC01-hai-suat-com-hook-2560x1440.jpg",by["1"][0]["start"],by["1"][-1]["end"],1)
add("INTRO",ROOT/"gioi-thieu-nam-cao/minh-hoa-nha-van-1940-lao-hac.jpg",by["intro"][0]["start"],by["intro"][-1]["end"],None)
asset={b["scene"]:(ROOT/"video-15-phut"/b["asset_ngang"]).resolve() for b in TL["blocks"] if b.get("scene")}
overlays={b["scene"]:b["overlays"] for b in TL["blocks"] if b.get("scene")}
for sc in range(2,65):
    rows=by[str(sc)]
    if sc==27:
        add("SC27",asset[27],rows[0]["start"],rows[-1]["end"],27)
        sr=by["27-show-meme"][0]
        # show block duration = line + 2s music tail taken from gap? extend to line end, clip loop/trim
        add("SHOW",ROOT/"video-15-phut/show-cau-vang-moi-ngang.mp4",sr["start"],sr["end"],None)
    else:
        add(f"SC{sc:02d}",asset[sc],rows[0]["start"],rows[-1]["end"],sc)
# render segments then concat with xfade via filter_complex (66 blocks)
inputs=[]; filters=[]
for i,b in enumerate(blocks):
    d=max(0.5,b["end"]-b["start"])
    if b["id"]=="SHOW":
        inputs+=["-stream_loop","-1","-t",f"{d+0.3:.3f}","-i",str(b["img"])]
        filters.append(f"[{i}:v]scale=1280:720,fps=24,trim=duration={d+0.3:.3f},setpts=PTS-STARTPTS[v{i}]")
    else:
        flip=",hflip" if (b["scene"] and b["scene"]%3==0) else ""
        inputs+=["-loop","1","-framerate","24","-t",f"{d+0.3:.3f}","-i",str(b["img"])]
        frames=int((d+0.3)*30)
        filters.append(f"[{i}:v]scale=1344:756{flip},crop=1280:720:x='32-32*t/{d+0.3:.3f}':y=18,trim=duration={d+0.3:.3f},setpts=PTS-STARTPTS[v{i}]")
# overlays inset/badge per scene (skip badge text VI? badges are images, may contain VI text - skip badges, keep insets)
# xfade chain
cur="v0"; offset=blocks[0]["end"]-blocks[0]["start"]-0.3
for i in range(1,len(blocks)):
    out=f"x{i}"
    filters.append(f"[{cur}][v{i}]xfade=transition=fade:duration=0.3:offset={offset:.3f}[{out}]")
    cur=out; offset+=(blocks[i]["end"]-blocks[i]["start"])-0.3
filters.append(f"[{cur}]subtitles={JA}/phu-de-Nhat.ass:fontsdir=/usr/share/fonts/opentype/noto,format=yuv420p[vout]")
cmd=["ffmpeg","-y","-v","error",*inputs,"-i",str(JA/"audio-ja.m4a"),"-filter_complex",";".join(filters),
 "-map","[vout]","-map",f"{len(blocks)}:a","-t",f"{total:.3f}","-c:v","libx264","-preset","ultrafast","-crf","21","-profile:v","high","-pix_fmt","yuv420p",
 "-color_range","tv","-r","24","-c:a","aac","-b:a","192k","-movflags","+faststart",str(JA/"Lao-Hac-tieng-Nhat-test-ngang.mp4")]
print("blocks",len(blocks),"total",round(total,2)); subprocess.run(cmd,check=True)
print("done")
