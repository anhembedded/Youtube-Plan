"""Build the v2.35 artwork revision against the exact v2.34 story and audio clock."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
PILOT = HERE.parents[1]
EN = PILOT / "long/en"
PRODUCE = EN / "produce"
PREP = HERE.parent / "dynamic-motion-comic/preparation"
sys.path.insert(0, str(HERE.parent / "native-v234"))

from render_native import (FPS, SIZE, Shot, affine, balloon_rows, camera_keys,
                           encode_segments, ffmpeg, frames, joined, load, probe, video)

# The source begins at 03.1 of Opening D on the v2.34 timeline at 06.1.
# Replace complete touched shots so a single scene never switches art style mid-hold.
OPEN_START = 6.1
OPEN_STOP = 3 + 689 / FPS  # Opening D HERO boundary, 22.9667 on its source clock
REPLAY = 494.6
OUTRO = 751.3
END_SCREEN = 7.0
TOTAL = OUTRO + 17.2 + END_SCREEN
ASSETS = PILOT / "assets/images/art-style-v235"
OPEN_DIR = PRODUCE / "VP-042_opening-style-revision"
OUTRO_DIR = PRODUCE / "VP-043_signature-outro-expression-revision"


def save_json(path, value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")


def file_map(names, relative):
    entries = {}
    for key,name in names.items():
        assert (ASSETS/name).is_file(),name
        entries[key] = {"file":f"{relative}/assets/images/art-style-v235/{name}"}
    return entries


def project(path, source, project_id, title, timeline):
    model = load(PRODUCE / source / "project.json")
    model.update(id=project_id,name=title)
    model["inputs"]["timeline"] = timeline
    path.mkdir(exist_ok=True)
    save_json(path/"project.json",model)


def author_opening():
    opening = load(PREP/"timeline.json")
    opening["comment"]="v2.35 replacement artwork for complete opening beats named in Owner review."
    pictures = {
        "O0":"bath.jpg","FIT-SETUP":"question.jpg","FitQuestion":"question.jpg",
        "FitThrow":"fit-throw.jpg","FitQuestionSmall":"question.jpg","FitThrowSmall":"fit-throw.jpg",
        "FitWinner":"fit-winner.jpg","GlassesWideSafe":"glasses.jpg","GlassesDetailSafe":"detail-glasses.jpg",
        "StarInterrupt":"detail-star.jpg","DetailGlasses":"detail-glasses.jpg","CheekTallSafe":"detail-star.jpg",
        "DetailStar":"detail-star.jpg","DetailLip":"detail-lip.jpg","DetailStrap":"detail-strap.jpg",
        "PERFUME-SETUP":"spray.jpg","PerfumeFirst":"spray.jpg","PerfumeEyes":"perfume-eyes.jpg",
        "PerfumePayoff":"laugh.jpg","PerfumeSettle":"perfume-settle.jpg",
    }
    opening["pictures"].update(file_map(pictures,"../../.."))
    panels = next(track for track in opening["tracks"] if track["name"]=="prep-panel-choreography")
    next(c for c in panels["clips"] if c["id"]=="HOLD-PerfumeEyes")["layer"]["picture"]="PerfumeSettle"
    focal = {
        "FitQuestion": [.55,.45], "FitQuestionSmall": [.50,.44],
        "FitThrow": [.54,.43], "FitThrowSmall": [.49,.47], "FitWinner": [.54,.45],
        "GlassesDetailSafe": [.49,.43], "StarInterrupt": [.57,.46],
        "DetailGlasses": [.53,.42], "CheekTallSafe": [.55,.43], "DetailStar": [.55,.45],
        "DetailLip": [.51,.45], "DetailStrap": [.47,.42],
        "PerfumeFirst": [.53,.47], "PerfumeEyes": [.51,.47], "PerfumeSettle": [.48,.47],
    }
    gutters = {
        "FIT2-FitQuestion": [[.023,.04],[.464,.04],[.464,.96],[.023,.96]],
        "FIT2-FitThrow": [[.485,.10],[.96,.052],[.97,.94],[.485,.93]],
        "FIT3-FitWinner": [[.433,.07],[.966,.045],[.971,.957],[.433,.95]],
        "STAR-DetailStar": [[.467,.12],[.95,.07],[.967,.93],[.467,.9]],
        "SURPRISE-PerfumeEyes": [[.410,.145],[.954,.05],[.968,.948],[.410,.942]],
        "HOLD-PerfumeEyes": [[.410,.145],[.954,.05],[.968,.948],[.410,.942]],
    }
    for cue in panels["clips"]:
        layer=cue["layer"]
        if layer.get("picture") in focal:
            layer.update(placement="panel",focal=focal[layer["picture"]])
        if cue["id"] in gutters:
            layer["polygon"]=gutters[cue["id"]]

    save_json(PREP/"timeline.opening-v235.json",opening)
    project(OPEN_DIR,"VP-040_opening-d-delivery","VP-042","pilot01-opening-v235",
            "../../../../owner-review/dynamic-motion-comic/preparation/timeline.opening-v235.json")



def author_outro():
    outro = load(EN/"timeline.outro-lineup-voice-v224.json")
    outro["comment"]="Gemma matched adult sprites and six acted reactions, original voice takes."
    outro["pictures"].update(file_map({f"gem-{i}":f"gemma-{i}.png" for i in range(8)},"../.."))
    picture = outro["tracks"][0]["clips"]
    next(c for c in picture if c["id"]=="end-screen")["duration"]=END_SCREEN
    gemma = next(t for t in outro["tracks"] if t["name"]=="gemma")
    gemma["clips"] = [
        pose("remembers",0,0,1.03,[(0,0),(.73,0),(1,18)]),
        pose("hops",1,1.03,1.50,[(1.03,-38),(1.19,-127),(1.41,-31)]),
        pose("lands",1,1.50,1.94,[(1.5,-21),(1.605,21),(1.81,0)]),
        pose("speaks-notebook",4,1.94,6.10,[(1.94,12),(2.21,0),(4.05,-5),(6.04,0)]),
        pose("listens-to-cap",5,6.10,8.87,[(6.10,0),(7.7,5),(8.78,0)]),
        pose("proud-reply",2,8.87,11.10,[(8.87,0),(9.21,-8),(10.6,0)]),
        pose("playful-payoff",6,11.10,12.42,[(11.10,0),(11.48,-6),(12.38,0)]),
        pose("waves-speaking",3,12.42,14.87,[(12.42,8),(12.73,0),(13.65,-7),(14.82,0)]),
        pose("listens-and-settles",7,14.87,17.20,[(14.87,0),(15.75,4),(16.5,-4),(17.1,0)]),
    ]
    score = next(t for t in outro["tracks"] if t["name"]=="outro-score")
    next(c for c in score["clips"] if c["id"]=="farewell-jingle")["end"]=17.2+END_SCREEN
    save_json(EN/"timeline.outro-v235.json",outro)
    project(OUTRO_DIR,"VP-033_signature-outro-voice","VP-043","pilot01-signature-outro-v235",
            "../../timeline.outro-v235.json")


def pose(name, asset, start, end, motion):
    return {
        "id":f"Gemma-{name}","start":start,"end":end,
        "layer": {
            "fx":"micro-push","picture":f"gem-{asset}","dz":0,"transparent":True,
            "keys":[{"t":t,"y":y,"ease":"smooth"} for t,y in motion],
        },
    }


def local_opening(output):
    source = OPEN_DIR/"build/pilot01-opening-v235.mkv"
    start,stop = frames(OPEN_START),frames(OPEN_STOP)
    keys=list(camera_keys())[start:stop]
    # Cache only Comic FX that overlap the replacement. Both passes use the same clean shot.
    bubbles={}
    for i,patch,_,_ in balloon_rows():
        if start<=i<stop:
            bubbles.setdefault(i,[]).append(patch)
    cap=cv2.VideoCapture(str(source))
    cap.set(cv2.CAP_PROP_POS_FRAMES,frames(OPEN_START-3))
    command=["ffmpeg","-v","error","-y","-nostdin","-f","rawvideo","-pix_fmt","bgr24",
             "-s","1920x1080","-r","30","-i","pipe:0","-an","-c:v","h264_nvenc",
             "-preset","p5","-cq","17","-b:v","0","-pix_fmt","yuv420p"]
    comic,clean=output/"opening-comic-v235.mp4",output/"opening-replay-v235.mp4"
    flashes=[]
    previous=None
    try:
        with subprocess.Popen([*command,str(comic)], stdin=subprocess.PIPE) as on, \
             subprocess.Popen([*command,str(clean)], stdin=subprocess.PIPE) as off:
            try:
                for index,key in enumerate(keys,start=start):
                    ok,image=cap.read()
                    if not ok:
                        raise ValueError(f"Opening D ended at frame {index}")
                    image=affine(image,*key)
                    thumb=cv2.resize(image,(96,54),interpolation=cv2.INTER_AREA)
                    gray=cv2.cvtColor(thumb,cv2.COLOR_BGR2GRAY)
                    # An empty paper frame can leak at an exact panel-boundary cut.
                    # Bridge that frame with the preceding complete comic page.
                    if gray.mean()>160 and gray.std()<12:
                        assert previous is not None
                        image=previous.copy()
                        flashes.append(round(index/FPS,3))
                    previous=image.copy()
                    off.stdin.write(image.tobytes())
                    for (x0,y0,x1,y1),ink,alpha in bubbles.get(index,()):
                        area=image[y0:y1,x0:x1]
                        area[:]=np.rint(ink*alpha+area*(1-alpha)).astype(np.uint8)
                    on.stdin.write(image.tobytes())
            finally:
                on.stdin.close()
                off.stdin.close()
            if on.wait() or off.wait():
                raise RuntimeError("Opening replacement encode failed")
    finally:
        cap.release()
    video(comic,stop-start)
    video(clean,stop-start)
    return flashes


def outro_with_captions(output):
    path=OUTRO_DIR/"build/pilot01-signature-outro-v235.mkv"
    target=output/"outro-v235-captioned.mp4"
    subtitles="owner-review/signature-outro/outro-dialogue-voice.srt"
    # The previous review used on-picture captions here. Reapply its exact cue text and clock.
    subtitles_filter=(
        "drawbox=x=0:y=894:w=iw:h=186:color=0x24202a@0.86:t=fill:enable='lt(t,17.2)',"
        f"subtitles='{subtitles}':"
        "force_style='FontName=Arial,FontSize=18,Bold=1,PrimaryColour=&H00F1E8F6,Outline=0,Shadow=0,MarginV=11'"
    )
    subprocess.run(["ffmpeg","-nostdin","-hide_banner","-loglevel","error","-y","-i",str(path),
                    "-map","0:v:0","-vf",subtitles_filter,"-an","-c:v","h264_nvenc",
                    "-cq","17","-b:v","0","-pix_fmt","yuv420p",str(target)],cwd=PILOT,check=True)
    video(target,frames(TOTAL)-frames(OUTRO))
    return target


def splice(baseline, output):
    picture = output/"v235-picture.mp4"
    target = output/"pilot01-v235-1080p-review.mp4"
    draft = target.with_suffix(".pending.mp4")
    outro = outro_with_captions(output)
    flashed=local_opening(output)
    opening_len=frames(OPEN_STOP)-frames(OPEN_START)
    sources={"base":baseline,"comic":output/"opening-comic-v235.mp4",
             "replay":output/"opening-replay-v235.mp4","outro":outro}
    cuts=[
        Shot("base",0,frames(OPEN_START)), Shot("comic",0,opening_len),
        Shot("base",frames(OPEN_STOP),frames(REPLAY+OPEN_START)-frames(OPEN_STOP)),
        Shot("replay",0,opening_len),
        Shot("base",frames(REPLAY+OPEN_STOP),frames(OUTRO)-frames(REPLAY+OPEN_STOP)),
        Shot("outro",0,frames(TOTAL)-frames(OUTRO)),
    ]
    assert sum(shot.frames for shot in cuts)==frames(TOTAL)
    encode_segments(cuts,[joined(range(len(cuts)),"picture")],picture,sources)
    video(picture,frames(TOTAL))
    metadata=output/"chapters.ffmeta"
    original=probe(baseline)["chapters"]
    chapters=[]
    for i,c in enumerate(original):
        end=TOTAL if i==len(original)-1 else float(c["end_time"])
        chapters.append((float(c["start_time"]),round(end,3),c["tags"]["title"]))
    text=[";FFMETADATA1","title=Weekend Plans - 1080p review v2.35"]
    for start,end,title in chapters:
        text.extend(["[CHAPTER]","TIMEBASE=1/1000",f"START={round(start*1000)}",f"END={round(end*1000)}",f"title={title}"])
    metadata.write_text("\n".join(text)+"\n",encoding="utf-8")
    # Preserve the original episode mix and apply a fade after all dialogue has ended.
    sound=f"atrim=end={TOTAL:.3f},afade=t=out:st={TOTAL-1.05:.3f}:d=1.05"
    ffmpeg("-i",picture,"-i",baseline,"-i",metadata,"-map","0:v:0","-map","1:a:0",
           "-af",sound,"-map_metadata",2,"-map_chapters",2,"-c:v","copy","-c:a","aac",
           "-b:a","192k","-movflags","+faststart",draft)
    video(draft,frames(TOTAL))
    actual=[(float(c["start_time"]),float(c["end_time"]),c["tags"]["title"]) for c in probe(draft)["chapters"]]
    assert actual==chapters,(actual,chapters)
    ffmpeg("-xerror","-i",draft,"-map","0:v:0","-map","0:a:0","-f","null","-")
    with draft.open("rb") as handle:
        sha=hashlib.file_digest(handle,"sha256").hexdigest()
    notes = {
        "paper_flash_frames_bridged":flashed,
        "file":target.name,"sha256":sha,"duration":round(TOTAL,3),"frames":frames(TOTAL),
        "resolution":SIZE,"fps":FPS,"end_screen":END_SCREEN,"chapters":chapters,
        "opening_regenerated_range":[OPEN_START,frames(OPEN_STOP)/FPS],
        "replay_regenerated_range":[REPLAY+OPEN_START,REPLAY+frames(OPEN_STOP)/FPS],
    }
    draft.replace(target)
    save_json(output/"v235-measurements.json",notes)
    print(notes,flush=True)



def review_cut(baseline, output):
    target=output/"pilot01-v235-1080p-review.mp4"
    def audio(path, start):
        args=["ffmpeg","-v","error","-ss",str(start),"-i",str(path),"-t","1.2",
              "-map","0:a:0","-ac","1","-ar","8000","-f","f32le","-"]
        return np.frombuffer(subprocess.check_output(args),dtype=np.float32)

    matches={}
    for t in (7.0, 23.1, 40.1, 235.5, 502.0, 752.7, 761.3, 766.6):
        a,b=audio(baseline,t),audio(target,t)
        corr=float(np.corrcoef(a,b)[0,1])
        assert corr>.99,(t,corr)
        matches[t] = round(corr,5)
    args=["ffmpeg","-v","error","-i",str(target),"-an","-vf","fps=2,scale=96:54:flags=area",
          "-pix_fmt","gray","-f","rawvideo","-"]
    thumb=np.frombuffer(subprocess.check_output(args),dtype=np.uint8).reshape(-1,54,96)
    dark=np.flatnonzero(np.quantile(thumb,.99,axis=(1,2))<16)
    assert len(thumb)==round(TOTAL*2) and not len(dark),(len(thumb),dark)
    opening=output/"opening-replay-v235.mp4"
    args=["ffmpeg","-v","error","-i",str(opening),"-an","-vf","scale=96:54",
          "-pix_fmt","gray","-f","rawvideo","-"]
    cut=np.frombuffer(subprocess.check_output(args),dtype=np.uint8).reshape(-1,54*96)
    assert not np.any((cut.std(axis=1)<12)&(cut.mean(axis=1)>160))
    info=load(output/"v235-measurements.json")
    info["audio_matches"]=matches
    info["whole_cut_2fps"]={"samples":len(thumb),"near_black":dark.tolist()}
    save_json(output/"v235-measurements.json",info)
    for name,start,end in [("opening",5.0,27.0),("outro",OUTRO,TOTAL)]:
        ffmpeg("-ss",start,"-i",target,"-t",f"{end-start:.3f}","-map","0:v:0","-map","0:a:0",
               "-vf","scale=1280:720","-c:v","h264_nvenc","-cq","21","-b:v",0,
               "-c:a","aac","-b:a","144k","-movflags","+faststart",output/f"{name}-v235-review.mp4")
    print("QC complete",matches,flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step",choices=("opening","outro","splice","qc"))
    parser.add_argument("--baseline",type=Path)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    if args.step=="opening":
        author_opening()
    elif args.step=="outro":
        author_outro()
    else:
        if args.baseline is None or args.output is None:
            parser.error("splice requires --baseline and --output")
        args.output.mkdir(parents=True,exist_ok=True)
        if args.step=="splice":
            splice(args.baseline,args.output)
        else:
            review_cut(args.baseline,args.output)


if __name__=="__main__":
    main()
