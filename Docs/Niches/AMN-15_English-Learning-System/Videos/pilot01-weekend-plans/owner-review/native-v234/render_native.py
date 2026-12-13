"""Rebuild Pilot 01 delivery picture from the source cut, then reuse the approved mix."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import json
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
PILOT = HERE.parents[1]
ROOT = next(parent for parent in PILOT.parents if (parent / "tools/vidkit").is_dir())
sys.path.insert(0, str(ROOT / "tools/vidkit"))
sys.path.insert(0, str(HERE.parent / "camera-v230"))

from rebuild_camera_v230 import DIRECTED, ease
from vidkit.comic.impl.extracted_bubble_overlay import ExtractedBubbleOverlayLayer
from vidkit.comic.models import SpeechBubbleSpec
from vidkit.core import Ctx, Picture, Span, Theme
from vidkit.core.impl.pillow_canvas import PillowCanvas

EN = PILOT / "long/en"
REVIEW = HERE.parent
PRODUCE = EN / "produce"
SIZE = (1920, 1080)
FPS = 30
STORY_SECONDS = 226.5
OPENING_SECONDS = 45.4
FONT_DIR = ROOT / "Resources/Fonts"
REFERENCE = REVIEW / "comic-story-replay/pilot01-v233-notebook-full-review.mp4"
SOURCES = {
    "opening": PRODUCE / "VP-040_opening-d-delivery/build/pilot01-opening-d-delivery.mkv",
    "lessons": PRODUCE / "VP-032_directors-cut/build/pilot01-v224-directors-cut-candidate.mkv",
    "hook": PRODUCE / "VP-041_hook-v220-delivery/build/pilot01-hook-v220-delivery.mkv",
    "gallery": REVIEW / "pacing-pass/environment-v2.15/ENV06-B-v215-travel-grid-gallery.mp4",
    "cafe": REVIEW / "pacing-pass/environment-v2.15/ENV05-E-v215-coffee-eyeline-and-reaction.mp4",
    "market": REVIEW / "pacing-pass/environment-v2.15/ENV07-B-v215-crossing-and-entry.mp4",
    "laugh": PILOT / "assets/images/s04-v228/VA-842_s04-gemma-tv-laugh.png",
    "settle": PILOT / "assets/images/s04-v228/VA-843_s04-gemma-settles.png",
    "outro": REVIEW / "signature-outro/pilot01-gemma-cap-outro-with-voice.mp4",
    "replay_title": REVIEW / "comic-story-replay/story-replay-title-v225.jpg",
}


@dataclass(frozen=True)
class Shot:
    source: str
    start: int
    frames: int
    hold: bool = False
    effect: str = ""


def frames(seconds):
    return round(seconds * FPS)


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def run(*args):
    return subprocess.run(list(map(str, args)), check=True)


def ffmpeg(*args):
    return run("ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", *args)


def probe(path):
    return json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams",
                      "-show_chapters","-of","json",str(path)]))


def video(path, expected_frames):
    stream = next(item for item in probe(path)["streams"] if item["codec_type"] == "video")
    assert (stream["width"], stream["height"], stream["r_frame_rate"]) == (*SIZE, "30/1"), stream
    assert int(stream["nb_frames"]) == expected_frames, (path,stream["nb_frames"],expected_frames)


def section(shots, start, count):
    """Extract a number of frames from a picture edit without changing source timing."""
    stop = start + count
    section_start = 0
    taken = []
    for shot in shots:
        section_end = section_start + shot.frames
        keep_start = max(start, section_start)
        keep_stop = min(stop, section_end)
        if keep_start < keep_stop:
            delta = 0 if shot.hold else keep_start - section_start
            taken.append(Shot(shot.source, shot.start+delta, keep_stop-keep_start, shot.hold, shot.effect))
        if section_end >= stop:
            break
        section_start = section_end
    assert sum(shot.frames for shot in taken) == count, (start,count,taken)
    return taken


def base_scene_edit():
    opening = [Shot("opening", 0, frames(OPENING_SECONDS)), Shot("lessons", 0, frames(460))]
    v226 = load(REVIEW / "comic-story-replay/pilot01-v226-edit-map.json")
    restored = []
    for item in v226["story_master_segments"]:
        count = frames(item["end"]-item["start"])
        start = frames(item["picture_in"])
        if item["picture"] == "lesson_master":
            restored.extend(section(opening, start, count))
        else:
            restored.append(Shot(item["picture"], start, count))
    return restored


def before_camera():
    base = base_scene_edit()
    # v2.27 positions are in the v2.26 story clock.
    recipe = [
        (0,32.3),(32.7,.4,"hold"),(32.7,1.8),(34.4,1.3,"phone"),
        (35.8,34.0),(69.8,3.2,"sofa_camera"),(73,7.8),("cafe",3.7,2),
        (80.8,35.6),(116.9,.5,"hold"),(116.9,4.6),(122.6,1.8,"hold"),
        (123.3,38.6),(161.8,.1),(162,3.2),("market",15.4,3.4),(165.6,55.9),
    ]
    shots = []
    for row in recipe:
        if isinstance(row[0],str):
            name, start, duration = row
            shots.append(Shot(name,frames(start),frames(duration)))
            continue
        start,duration,*fx = row
        effect = fx[0] if fx else ""
        hold = effect in {"phone","hold"}
        if hold or effect:
            picture, = section(base,frames(start),1 if hold else frames(duration))
            shots.append(Shot(picture.source,picture.start,frames(duration),hold,effect))
        else:
            shots.extend(section(base,frames(start),frames(duration)))
    assert sum(shot.frames for shot in shots)==frames(STORY_SECONDS)
    return shots


def still_of(shots, time, duration):
    shot, = section(shots,frames(time),1)
    return Shot(shot.source,shot.start,frames(duration),True)


def s04_edit():
    draft = before_camera()
    lead = [*section(draft,0,frames(62.1)),still_of(draft,62.5,.8),
            *section(draft,frames(62.6),frames(1.4)),
            Shot("laugh",0,frames(2.1),True,"laugh_crop"),
            Shot("settle",0,frames(3.4),True)]
    outgoing = [still_of(draft,62.5,3.5)]
    incoming = [still_of(draft,73.3,.3),*section(draft,frames(73.3),frames(2.7))]
    tail = section(draft,frames(76),frames(STORY_SECONDS-76))
    assert sum(s.frames for s in lead) == frames(69.8)
    return lead,outgoing,incoming,tail


class PilotFonts:
    @lru_cache(maxsize=128)
    def load_role(self, role, size):
        assert role == "display", role
        return ImageFont.truetype(str(FONT_DIR / "Kalam-Bold.ttf"), size)


def phone_plate(path):
    source = PILOT / "assets/images/comic-bubbles/VA-833_paper-narration.png"
    plate = Image.new("RGBA", SIZE)
    sx, sy = SIZE[0]/854, SIZE[1]/480

    def box(bounds):
        return tuple(round(v*(sy if i%2 else sx)) for i,v in enumerate(bounds))

    with Image.open(source) as paper:
        texture = paper.crop((225,65,942,355)).convert("RGB").resize(box((370,445)),Image.Resampling.LANCZOS)
    plate.paste(texture,box((470,16)))
    pen = ImageDraw.Draw(plate)
    pen.rectangle(box((471,17,839,459)),outline="#4b302e",width=7)
    pen.rounded_rectangle(box((555,94,763,390)),radius=52,fill="#382837",outline="#d6b698",width=7)
    pen.rounded_rectangle(box((565,107,753,374)),radius=38,fill="#533a4f",outline="#b68493",width=4)
    pen.rectangle(box((574,134,744,348)),fill="#eddbbd")
    pen.rounded_rectangle(box((636,124,682,128)),radius=4,fill="#d7aeb5")
    pen.text(box((659,171)),"Cap",font=ImageFont.truetype(str(FONT_DIR/"Kalam-Bold.ttf"),81),
             anchor="mm",fill="#423142")
    pen.ellipse(box((633,221,685,273)),fill="#456855")
    handset = ((646,232),(652,230),(658,239),(654,245),(658,249),(663,252),
               (669,250),(675,257),(669,263),(663,263),(651,255),(645,245))
    pen.polygon([box(point) for point in handset],fill="#faf0dc")
    pen.text(box((659,307)),"Call connected",font=ImageFont.truetype(str(FONT_DIR/"NunitoSans-Variable.ttf"),45),
             anchor="mm",fill="#423142")
    plate.save(path)


def encode_segments(entries, groups, output, sources, phone=None):
    """Trim the source video clock, render the shot effects, and join the resulting picture."""
    ordered = dict.fromkeys(s.source for s in entries)
    if phone:
        sources = {**sources,"phone":phone}
        ordered["phone"] = None
    args = []
    indices = {}
    for i,key in enumerate(ordered):
        indices[key] = i
        media = sources[key]
        if media.suffix.lower() in {".png",".jpg"}:
            args.extend(["-loop",1,"-framerate",FPS])
        args.extend(["-i",media])
    filters = []
    for i,shot in enumerate(entries):
        start = shot.start
        finish = start + (1 if shot.hold else shot.frames)
        effect = ",crop=1376:774:258:22" if shot.effect=="laugh_crop" else ""
        if shot.effect=="sofa_camera":
            progress = f"min(1,on/{max(1,shot.frames-1)})"
            z = f"1+0.14*(1-cos(PI*{progress}))/2"
            effect += f",zoompan=z='{z}':x='(iw-iw/zoom)*0.85':y='(ih-ih/zoom)*0.23':d=1:s=1920x1080:fps=30"
        hold = f",tpad=stop_mode=clone:stop={shot.frames-1}" if shot.hold else ""
        label = f"v{i}" if shot.effect!="phone" else f"raw{i}"
        filters.append(f"[{indices[shot.source]}:v]fps=30,trim=start_frame={start}:end_frame={finish},"
                       f"setpts=PTS-STARTPTS{effect},scale=1920:1080:flags=lanczos,setsar=1,format=yuv420p"
                       f"{hold},settb=1/30[{label}]")
        if shot.effect=="phone":
            filters.append(f"[raw{i}][{indices['phone']}:v]overlay=shortest=1[v{i}]")
    filters.extend(groups)
    ffmpeg(*args,"-filter_complex_threads",2,"-filter_complex",";".join(filters),"-map","[picture]",
           "-an","-c:v","h264_nvenc","-cq",17,"-b:v",0,"-movflags","+faststart",output)


def joined(indices, label):
    values = [f"v{i}" if isinstance(i,int) else i for i in indices]
    if len(values)==1:
        return f"[{values[0]}]null[{label}]"
    return "".join(f"[{i}]" for i in values)+f"concat=n={len(values)}:v=1:a=0[{label}]"


def render_base(output):
    lead,outgoing,incoming,tail = s04_edit()
    a,b,c = len(lead),len(lead+outgoing),len(lead+outgoing+incoming)
    phone = output.parent / "phone-1080.png"
    phone_plate(phone)
    encode_segments(lead+outgoing+incoming+tail, [
        joined(range(b,c),"window"),"[window]settb=1/30[window30]",
        f"[v{a}][window30]xfade=duration=0.3:offset=3.2[sofa]",
        joined([*range(a),"sofa",*range(c,c+len(tail))],"picture"),
    ],output,SOURCES,phone)
    video(output,frames(STORY_SECONDS))


def camera_keys():
    for cue in load(REVIEW / "camera-v230/story-camera-cues.json"):
        _,_,_,_,x,y,_ = next(row for row in DIRECTED if row[0]<=cue["start"]<row[1])
        start,stop = frames(cue["start"]),frames(cue["end"])
        amount = cue["crop_percent"]/100
        for i in range(start,stop):
            u = ease((i-start)/max(1,stop-start-1))
            mode = cue["mode"]
            px,py = x,y
            if mode=="pull":
                z = amount*(1-.93*u)
            elif mode=="drift":
                z,px,py = amount*(.62+.38*u),x-.24+.37*u,y-.07+.14*u
            elif mode=="panels":
                z = amount*(.22+.78*u)
            else:
                z = amount*(.07+.93*u)
            if 69.8<=cue["start"]<73 and i>=stop-15:
                z *= (stop-i-1)/14
            yield z,px,py


def affine(frame, z, x, y):
    if not z:
        return frame
    width,height = SIZE
    matrix = np.float32([[1+z,0,-z*width*x],[0,1+z,-z*height*y]])
    return cv2.warpAffine(frame,matrix,SIZE,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)


def mirror(frame, i):
    if not frames(27)<=i<frames(28.7):
        return frame
    w,h = SIZE
    z = 1.60 + .043*(i-frames(27))/frames(1.7)
    matrix = np.float32([[z,0,w*(.5-z*268/854)],[0,z,h*(.5-z*199/480)]])
    image = cv2.warpAffine(frame,matrix,SIZE,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    cv2.rectangle(image,(7,7),(w-9,h-9),(194,224,238),11,cv2.LINE_AA)
    if frames(27.2)<=i<frames(27.8):
        j = (i-frames(27.2))//3
        strength = (1,1,.87,.64,.36,.10)[j]
        size = (9,14,13,11,10,9)[j]*w/854
        overlay = image.copy()
        for x,y,ratio in ((414,147,1),(439,133,.46)):
            shape = np.float32([[0,-1],[.27,-.29],[1,0],[.27,.26],[0,1],[-.26,.26],[-1,0],[-.26,-.29]])
            points = np.int32(shape*size*ratio + [x*w/854,y*h/480])
            cv2.fillConvexPoly(overlay,points,(154,226,255),cv2.LINE_AA)
            cv2.polylines(overlay,[points],True,(44,42,88),4,cv2.LINE_AA)
        image = cv2.addWeighted(overlay,strength,image,1-strength,0)
    return image


def encode_frames(path, pictures):
    pending = path.with_suffix(".pending.mp4")
    command = ["ffmpeg","-nostdin","-v","error","-y","-f","rawvideo","-pixel_format","bgr24",
               "-video_size","1920x1080","-r","30","-i","pipe:0","-an","-c:v","h264_nvenc",
               "-preset","p5","-cq","18","-b:v","0","-pix_fmt","yuv420p",str(pending)]
    with subprocess.Popen(command,stdin=subprocess.PIPE) as output:
        try:
            for image in pictures:
                output.stdin.write(image.tobytes())
        finally:
            output.stdin.close()
        if output.wait():
            raise subprocess.CalledProcessError(output.returncode,command)
    video(pending,frames(STORY_SECONDS))
    pending.replace(path)


def camera_picture(path):
    cap = cv2.VideoCapture(str(path))
    try:
        for i,key in enumerate(camera_keys()):
            ok,image = cap.read()
            assert ok,i
            if i==frames(29.4):
                cap.set(cv2.CAP_PROP_POS_FRAMES,i+3)
                ok,image = cap.read()
                assert ok,i
                cap.set(cv2.CAP_PROP_POS_FRAMES,i+1)
            yield mirror(affine(image,*key),i)
    finally:
        cap.release()


def balloon_rows():
    story = load(EN/"timeline.story-comic-v230.json")
    ctx = Ctx(Theme(),PilotFonts(),None,None)
    fields = {"text_box_ratio","font_role","pop_seconds","max_font_ratio","target_phrase","hold_highlight"}
    for cue in story["tracks"][-1]["clips"]:
        layer = cue["layer"]
        source = (EN/story["pictures"][layer["picture"]]["file"]).resolve()
        spec = SpeechBubbleSpec(layer["style"],layer["text"],tuple(layer["box_ratio"]),
                                overlay_image_path=source,**{k:layer[k] for k in fields if k in layer})
        target = layer.get("target_span")
        start,end = cue["start"],cue["end"]
        if 26.1<=start<29.6:
            continue
        image = Picture(Image.open(source).convert("RGBA"),(0,0,0))
        onset = Span(start+target[0],start+target[1]) if target else None
        fx = ExtractedBubbleOverlayLayer(image,spec,Span(start,end),onset)
        native_size = fx._fit_size_at((start+end)/2,SIZE,ctx)
        assert native_size is not None,(cue["id"],spec.text)
        patches = {}
        for i in range(frames(start)-1,frames(end)+2):
            t = i/FPS
            if t<start or t>=end:
                continue
            advancing = t<start+spec.pop_seconds
            highlight = onset is not None and t>=onset.start and (spec.hold_highlight or t<onset.end)
            key = (i if advancing else None,highlight)
            if key not in patches:
                canvas = PillowCanvas(SIZE,clear=True)
                fx.draw(canvas,t,ctx)
                bbox = canvas.image.getbbox()
                assert bbox is not None,cue["id"]
                rgba = np.asarray(canvas.image.crop(bbox))
                patches[key] = bbox,rgba[:,:,:3][:,:,::-1].astype(np.float32),rgba[:,:,3:4].astype(np.float32)/255
            yield i,patches[key],cue["id"],native_size


def comic_picture(path, patches):
    cap = cv2.VideoCapture(str(path))
    try:
        for i in range(frames(STORY_SECONDS)):
            ok,image = cap.read()
            assert ok,i
            for (x0,y0,x1,y1),rgb,alpha in patches.get(i,()):
                area = image[y0:y1,x0:x1]
                area[:] = np.rint(rgb*alpha + area*(1-alpha)).astype(np.uint8)
            yield image
    finally:
        cap.release()


def build_story(output):
    base = output/"story-source-1080p.mp4"
    clean = output/"story-clean-1080p.mp4"
    comic = output/"story-comic-1080p.mp4"
    render_base(base)
    print("1080p30 story source edit built",flush=True)
    encode_frames(clean,camera_picture(base))
    patches = {}
    font_sizes = {}
    for i,patch,name,size in balloon_rows():
        patches.setdefault(i,[]).append(patch)
        font_sizes[name] = size
    encode_frames(comic,comic_picture(clean,patches))
    (output/"bubble-font-sizes.json").write_text(json.dumps(font_sizes,indent=2)+"\n",encoding="utf-8")
    print(f"1080p30 story with and without overlay built, {len(font_sizes)} bubble cues",flush=True)


def assemble(output):
    # v2.33 is the approved duration, chapters and mix. Picture is rebuilt separately.
    sources = {**SOURCES,
               "comic":output/"story-comic-1080p.mp4",
               "cinematic":output/"story-clean-1080p.mp4",
               "notebook":output/"notebook-revision/notebook-v233-voiced-cues.mp4"}
    lesson_in = lambda seconds: frames(seconds-OPENING_SECONDS)
    cut = [
        Shot("comic",0,frames(226.5)),
        Shot("lessons",lesson_in(215.8),frames(8.0)),
        Shot("notebook",frames(8.0),frames(147)),
        Shot("lessons",lesson_in(351.6),frames(103.6)),
        Shot("replay_title",0,frames(9.5),True),
        Shot("cinematic",0,frames(226.5)),
        Shot("lessons",lesson_in(455.2),frames(30.2)),
        Shot("outro",0,frames(29.2)),
    ]
    length = sum(shot.frames for shot in cut)
    assert length==frames(780.5)
    picture = output/"full-picture-1080p.mp4"
    encode_segments(cut,[joined(range(len(cut)),"picture")],picture,sources)
    video(picture,length)
    target = output/"pilot01-v234-1080p-candidate.mp4"
    pending = target.with_suffix(".pending.mp4")
    ffmpeg("-i",picture,"-i",REFERENCE,"-map","0:v:0","-map","1:a:0","-map_chapters",1,
           "-map_metadata",1,"-metadata","title=Weekend Plans - 1080p review v2.34",
           "-c","copy","-movflags","+faststart",pending)
    video(pending,length)
    def chapters(path):
        return [(c["start_time"],c["end_time"],c["tags"]["title"]) for c in probe(path)["chapters"]]

    assert chapters(pending)==chapters(REFERENCE)
    ffmpeg("-xerror","-i",pending,"-map","0:v:0","-map","0:a:0","-f","null","-")
    with pending.open("rb") as file:
        sha = hashlib.file_digest(file,"sha256").hexdigest()
    pending.replace(target)
    print(f"{target} · {sha} · {length} frames",flush=True)


def review(target, output):
    """Compare the final clock, mix, and directed picture with the checked review."""
    def audio_hash(path):
        args = ["ffmpeg","-v","error","-i",str(path),"-map","0:a:0","-c:a","copy",
                "-f","hash","-hash","sha256","-"]
        return subprocess.check_output(args,text=True).strip()

    def thumbnail_stream(path, start, end, rate=2):
        args = ["ffmpeg","-v","error","-ss",str(start),"-i",str(path),"-t",str(end-start),
                "-an","-vf",f"fps={rate},scale=96:54:flags=area","-pix_fmt","gray",
                "-f","rawvideo","-"]
        return np.frombuffer(subprocess.check_output(args),np.uint8).reshape(-1,54,96)

    assert audio_hash(target)==audio_hash(REFERENCE)
    whole = thumbnail_stream(target,0,780.5)
    assert len(whole)==1561
    near_black = (np.flatnonzero(np.quantile(whole,.99,axis=(1,2))<16)/2).tolist()
    assert not near_black, near_black

    old = thumbnail_stream(REFERENCE,494.6,721.1,10)
    new = thumbnail_stream(target,494.6,721.1,10)
    delta = np.abs(new.astype(np.int16)-old.astype(np.int16)).mean(axis=(1,2))
    offset = np.arange(len(delta))/10
    for a,b in [(0,6.1),(6.1,35.8),(35.8,76),(76,226.5)]:
        local = delta[(offset>=a)&(offset<b)]
        assert float(np.median(local))<10, (a,b,float(np.median(local)))

    cues = load(output/"bubble-font-sizes.json")
    with target.open("rb") as file:
        digest = hashlib.file_digest(file,"sha256").hexdigest()
    result = {
        "file":target.name,"sha256":digest,"bytes":target.stat().st_size,
        "resolution":SIZE,"fps":FPS,"frames":frames(780.5),"duration":780.5,
        "chapters":[(c["start_time"],c["end_time"],c["tags"]["title"]) for c in probe(target)["chapters"]],
        "audio_hash":audio_hash(target),"audio_same_as_v233":True,
        "whole_cut_2fps":{"samples":len(whole),"near_black_timestamps":near_black},
        "replay_source_check":{"samples":len(delta),"median_delta":round(float(np.median(delta)),2),
                               "p90_delta":round(float(np.quantile(delta,.9)),2)},
        "bubble_cues":len(cues),"bubble_font_range":[min(cues.values()),max(cues.values())],
        "environment_inserts_upscaled":["cafe","gallery","market"],
    }
    (output/"delivery-qc.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2),flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step",choices=("story","assemble","plan","qc"))
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    if args.step=="plan":
        for name, group in zip(("lead","outgoing","incoming","tail"),s04_edit()):
            print(name,sum(s.frames for s in group)/FPS)
        assert len(list(camera_keys()))==frames(STORY_SECONDS)
        print("Fit checks",len({name for _,_,name,_ in balloon_rows()}))
        return
    args.output.mkdir(parents=True,exist_ok=True)
    if args.step=="story":
        build_story(args.output)
    elif args.step=="assemble":
        assemble(args.output)
    else:
        review(args.output/"pilot01-v234-1080p-candidate.mp4",args.output)


if __name__=="__main__":
    main()
