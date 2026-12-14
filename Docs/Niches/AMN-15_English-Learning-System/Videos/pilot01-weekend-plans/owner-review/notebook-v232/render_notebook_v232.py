"""Render the expanded five-Note storyboard with real source quotes and optional pickups."""
from argparse import ArgumentParser
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import json
import random
import re
from dataclasses import dataclass
import subprocess

import cv2
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = Path(__file__).resolve().parent
PILOT = HERE.parents[1]
ROOT = next(parent for parent in PILOT.parents if (parent / "tools/vidkit").is_dir())
DATA = json.loads((HERE / "notebook-cues.json").read_text(encoding="utf-8-sig"))
IMAGES = PILOT / "assets/images"
parser = ArgumentParser(description=__doc__)
parser.add_argument("--illustrated", action="store_true")
parser.add_argument("--master-dir", type=Path, help="Render 1080p30 to an external delivery directory")
parser.add_argument("--quote-patches", type=Path, help="Export the two corrected quote regions only")
args = parser.parse_args()
MASTER = args.master_dir is not None or args.quote_patches is not None
ILLUSTRATED = args.illustrated or MASTER
VERSION = "v233" if ILLUSTRATED else "v232"
DELIVERY = (args.master_dir or args.quote_patches) if MASTER else (HERE.parent / "notebook-v233" if ILLUSTRATED else HERE)
EXAMPLE_ART = IMAGES / f"notebook-{VERSION}"
AUDIO = PILOT / "assets/audio/lines"
FONTS = ROOT / "Resources/Fonts"
BASE = PILOT / "owner-review/comic-story-replay/pilot01-v231-two-viewings.mp4"
SCALE = 2 if MASTER else 1
W, H = 960 * SCALE, 540 * SCALE
FPS = 30 if MASTER else 24
INK, PINK, MUTED = "#372731", "#803957", "#684650"
SKINS = ["#efdebb", "#d6a0b1", "#d9b785", "#bdc3a4", "#ccb5c5"]
TARGETS = ["something came up", "take a rain check", "ended up", "pretty chill", "play it by ear"]


def ff(*args, **options):
    return subprocess.run(["ffmpeg", "-nostdin", "-y", "-hide_banner", "-loglevel", "error",
                           *map(str, args)], check=True, **options)


def scaled(coords):
    return tuple(n * SCALE for n in coords)


class LayoutDraw:
    """Apply the same design coordinates to review and delivery frames."""

    def __init__(self, image):
        self.ink = ImageDraw.Draw(image)

    def rectangle(self, box, *, width=1, **kwargs):
        self.ink.rectangle(scaled(box), width=width*SCALE, **kwargs)

    def rounded_rectangle(self, box, radius, *, width=1, **kwargs):
        self.ink.rounded_rectangle(scaled(box), radius*SCALE, width=width*SCALE, **kwargs)

    def polygon(self, points, **kwargs):
        self.ink.polygon([scaled(point) for point in points], **kwargs)

    def line(self, points, *, width=1, **kwargs):
        position = scaled(points) if isinstance(points[0], (float, int)) else [scaled(point) for point in points]
        self.ink.line(position, width=width*SCALE, **kwargs)

    def text(self, position, text, **kwargs):
        self.ink.text(scaled(position), text, **kwargs)

    def textlength(self, text, **kwargs):
        return self.ink.textlength(text, **kwargs) / SCALE


def font(size, display=False):
    name = "Kalam-Bold.ttf" if display else "NunitoSans-Variable.ttf"
    return ImageFont.truetype(str(FONTS/name),size*SCALE)


def wrapped(draw, text, face, limit):
    rows = [""]
    for word in text.split():
        trial = f"{rows[-1]} {word}".strip()
        if rows[-1] and draw.textlength(trial,font=face) > limit:
            rows.append(word)
        else:
            rows[-1] = trial
    return rows


def letter(draw, xy, text, face, width, target=""):
    left, y = xy
    highlight = re.search(re.escape(target),text,re.I) if target else None
    offset = 0
    for row in wrapped(draw,text,face,width):
        draw.text((left,y),row,font=face,fill=INK)
        if highlight:
            a=max(0,highlight.start()-offset)
            b=min(len(row),highlight.end()-offset)
            if a<b:
                draw.text((left+draw.textlength(row[:a],font=face),y),row[a:b],font=face,fill=PINK)
        y+=face.size/SCALE+5
        offset+=len(row)+1
    return y


PAPER=Image.open(IMAGES/"comic-bubbles/VA-833_paper-narration.png").convert("RGB").crop((190,55,968,368))


def torn(image, box, color, seed=7):
    x,y,x1,y1=box
    rng=random.Random(seed)
    top=[(n,y+rng.randrange(-4,4)) for n in range(x,x1+1,19)]
    bottom=[(n,y1+rng.randrange(-4,4)) for n in range(x1,x-1,-18)]
    pts=top+[(x1+1,y+3),(x1,y1-3)]+bottom+[(x,y1-4),(x,y+4)]
    d=LayoutDraw(image)
    d.polygon([(a+3,b+5) for a,b in pts],fill="#8f7069")
    texture=ImageOps.colorize(PAPER.convert("L"),black="#9f5c64",white=color)
    mask=Image.new("L",(W,H))
    LayoutDraw(mask).polygon(pts,fill=255)
    image.paste(ImageOps.fit(texture,(W,H)),(0,0),mask)
    d.line(pts+[pts[0]],fill="#886566",width=1)


def page(note_idx, title):
    canvas=ImageOps.fit(PAPER,(W,H)).convert("RGB")
    draw=LayoutDraw(canvas)
    draw.rectangle((10,10,949,529),outline="#9b736a",width=2)
    torn(canvas,(30,23,358,77),"#f5dce0",19)
    draw.text((52,32),"The Corner Notebook",font=font(30,True),fill=INK)
    draw.text((908,42),f"NOTE {note_idx+1:02}  ·  {title}",font=font(16),fill=MUTED,anchor="ra")
    return canvas,draw


def photo(canvas, path, box):
    x,y,w,h=box
    d=LayoutDraw(canvas)
    d.rectangle((x-8,y-8,x+w+8,y+h+20),fill="#faf0d9",outline="#7c5c58",width=2)
    with Image.open(path) as source:
        canvas.paste(ImageOps.fit(source.convert("RGB"),scaled((w,h))),scaled((x,y)))
    d.polygon([(x+w*.4,y-15),(x+w*.67,y-11),(x+w*.66,y+4),(x+w*.39,y+1)],fill="#d9b887")


def token(draw, label, box, color):
    x,y,x1,y1=box
    draw.rounded_rectangle(box,12,fill=color,outline="#9d7b71",width=2)
    wrapped_lines=wrapped(draw,label,font(24,True),x1-x-26)
    for i,row in enumerate(wrapped_lines):
        draw.text(((x+x1)//2,(y+y1)//2-14*(len(wrapped_lines)-1)+i*28),row,
                  font=font(24,True),fill=INK,anchor="mm")


def arrow(draw,x,y):
    draw.line((x,y,x+51,y),fill=PINK,width=5)
    draw.line([(x+33,y-11),(x+51,y),(x+33,y+11)],fill=PINK,width=5,joint="curve")


def story(note,i,show_quote):
    canvas,draw=page(i,"FROM THE STORY")
    photo(canvas,IMAGES/note["story"]["art"],(514,116,386,262))
    letter(draw,(55,137),note["phrase"],font(49,True),400)
    letter(draw,(55,282),note["story"]["caption"],font(25),389)
    if show_quote:
        torn(canvas,(45,407,917,502),"#fdf0d5")
        letter(draw,(67,421),note["story"]["quote"],font(33,True),826,TARGETS[i])
    return canvas


def example(note,i,number,line=None,highlight=True):
    ex=note["examples"][number]
    canvas,draw=page(i,f"EXAMPLE {number+1}")
    draw.text((55,105),ex["title"],font=font(48,True),fill=INK)
    art=EXAMPLE_ART/ex["art"]
    if art.is_file():
        photo(canvas,art,(493,153 if MASTER else 171,392,227))
        token(draw,ex["before"],(54,192,449,265),SKINS[i])
        if ILLUSTRATED:
            draw.line((251,272,251,293),fill=PINK,width=4)
            draw.line([(243,285),(251,293),(259,285)],fill=PINK,width=4,joint="curve")
        else:
            arrow(draw,221,282)
        token(draw,ex["after"],(54,301,449,374),"#fbefd1")
    else:
        torn(canvas,(49,185,426,344),"#f9ead2",13)
        torn(canvas,(534,185,912,344),SKINS[i],12)
        token(draw,ex["before"],(71,224,407,305),"#fbefd5")
        arrow(draw,451,264)
        token(draw,ex["after"],(551,224,895,305),"#fbefd5")
    if line:
        torn(canvas,(46,404,914,508),"#fff2da",23)
        letter(draw,(69,415),line["text"],font(35,True),820,TARGETS[i] if highlight else "")
    return canvas


def guide(note,i):
    canvas,draw=page(i,"WHEN TO USE IT")
    torn(canvas,(39,113,913,375),"#fef0d0",22)
    letter(draw,(69,153),note["phrase"],font(52,True),803,TARGETS[i])
    draw.line((71,247,865,247),fill="#b07583",width=3)
    letter(draw,(72,274),note["gloss"],font(38),796)
    for j,ex in enumerate(note["examples"]):
        token(draw,ex["title"],(56+j*440,414,461+j*440,479),SKINS[i])
    return canvas


def seconds(path):
    return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration",
                                         "-of","csv=p=0",str(path)]))


def say_time(text):
    return max(1.30,len(text.split())/2.55+.28)



@dataclass
class Stage:
    image: Image.Image
    duration: float
    reveals: tuple = ()
    photo_bounds: tuple | None = None
    accent: tuple | None = None


def ease(x):
    t = max(0, min(1, x))
    return t * t * (3 - 2 * t)


def clean_region(image, box):
    frame = image.copy()
    x0, y0, x1, y1 = box
    paper = ImageOps.fit(PAPER, (W, H))
    frame.paste(paper.crop(scaled(box)), scaled((x0, y0)))
    return frame


def art_drift(frame, box, t):
    x0,y0,x1,y1 = box
    width,height = x1-x0,y1-y0
    width,height = scaled((width,height))
    crop = frame.crop(scaled(box))
    inset = (1 + 6 * ease(t)) * SCALE
    cut = (inset*.47,inset*.26,width-inset*.62,height-inset*.8)
    frame.paste(crop.resize((width,height), Image.Resampling.LANCZOS, box=cut), scaled((x0,y0)))


def animated_stages(staged):
    # Keep the existing moving intro from the episode and animate cards from clean paper.
    intro = cv2.VideoCapture(str(BASE))
    intro.set(cv2.CAP_PROP_POS_MSEC, 226500)
    stop = round(DATA["intro_seconds"] * FPS)
    current_index = -1
    current = None
    for i in range(stop):
        source = min(79,i * 10 // FPS)
        if source > current_index:
            good, bgr = intro.read()
            assert good
            current = cv2.cvtColor(cv2.resize(bgr,(W,H),interpolation=cv2.INTER_LANCZOS4),cv2.COLOR_BGR2RGB)
            current_index = source
        yield current.tobytes()
    intro.release()
    elapsed = DATA["intro_seconds"]
    for stage in staged:
        start = round(elapsed*FPS)
        elapsed += stage.duration
        length = round(elapsed*FPS)-start
        reveals = []
        background = stage.image
        for bbox, when, duration, *options in stage.reveals:
            mode = options[0] if options else "wipe"
            background = clean_region(background,bbox)
            reveals.append((bbox,when,duration,mode,stage.image.crop(scaled(bbox)),background.crop(scaled(bbox))))
        final = stage.image.tobytes()
        accented = None
        if stage.accent:
            target, accent_at = stage.accent
            accented = target.tobytes()
            accent_box = (40,397,926,517)
            accent_card = target.crop(scaled(accent_box))
        for i in range(length):
            t=i/FPS
            if not stage.photo_bounds and all(t>=when+dur for _,when,dur,_,_,_ in reveals):
                yield accented if accented is not None and t >= accent_at else final
                continue
            frame = background.copy()
            if stage.photo_bounds:
                art_drift(frame,stage.photo_bounds,i/max(1,length-1))
            for (x0,y0,_,_), when, duration, mode, card, backing in reveals:
                phase=ease((t-when)/duration)
                if accented is not None and (x0,y0)==(40,397) and t >= accent_at:
                    card = accent_card
                if mode == "fade":
                    frame.paste(Image.blend(backing,card,phase),scaled((x0,y0)))
                else:
                    until=round(card.width*phase)
                    if until:
                        frame.paste(card.crop((0,0,until,card.height)),scaled((x0,y0)))
            yield frame.tobytes()


def encode_picture(folder, staged):
    picture = folder/"motion.mp4"
    cmd=["ffmpeg","-nostdin","-y","-hide_banner","-loglevel","error","-f","rawvideo",
         "-pixel_format","rgb24","-video_size",f"{W}x{H}","-framerate",str(FPS),"-i","pipe:0",
         "-an","-c:v","h264_nvenc","-preset","p5"]
    cmd += ["-cq","18","-b:v","0"] if MASTER else ["-b:v","800k"]
    cmd += ["-pix_fmt","yuv420p",str(picture)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as out:
        for frame in animated_stages(staged):
            out.stdin.write(frame)
        out.stdin.close()
        if out.wait():
            raise RuntimeError("Notebook picture encode failed")
    return picture


def phrase_onset(words,target):
    spoken=[re.sub(r"[^a-z']","",w["text"].casefold().replace("’","'")) for w in words]
    target_words=target.casefold().split()
    for i in range(len(spoken)-len(target_words)+1):
        if spoken[i:i+len(target_words)] == target_words:
            return words[i]["start"]
    return None


def render(folder):
    staged=[]
    audio=[]
    plan=[]
    pickup_dir=AUDIO/"v232-notebook"
    intro=AUDIO/"v221/ORI-01_story_to_notebook.mp3"
    audio.append((intro,.22))
    elapsed=DATA["intro_seconds"]
    missing=set()

    proof_path=HERE/"elevenlabs-audio-check.json"
    checked={r["file"]:r["words"] for r in json.loads(proof_path.read_text(encoding="utf-8"))} if proof_path.is_file() else {}

    def add(image,duration,reveals=(),art=None,accent=None):
        assert duration>0,duration
        staged.append(Stage(image,duration,reveals,art,accent))

    for i,note in enumerate(DATA["notes"]):
        note_at=elapsed
        quote=AUDIO/note["story"]["audio"]
        quote_len=max(4.5,seconds(quote)+.95)
        add(story(note,i,False),.70,(((498,98,916,407),.05,.46),))
        audio.append((quote,elapsed+.70))
        add(story(note,i,True),quote_len-.70,(((39,401,927,516),0,.24,"fade"),),(515,117,899,377))
        elapsed+=quote_len
        slots=[]
        for j,ex in enumerate(note["examples"]):
            slot=elapsed
            proposed=[(pickup_dir/l["file"],l) for l in ex["lines"]]
            lengths=[seconds(path)+.32 if path.is_file() else say_time(l["text"]) for path,l in proposed]
            minimum=DATA["stages"][f"example_{'ab'[j]}"][1]-DATA["stages"][f"example_{'ab'[j]}"][0]
            hold=max(1.15+sum(lengths)+.6,minimum)
            with_art=(EXAMPLE_ART/ex["art"]).is_file()
            if with_art:
                if MASTER:
                    panels=(((47,183,463,269),.03,.28,"fade"),((48,269,464,383),.31,.36,"fade"),
                            ((481,134,899,402),.54,.50,"fade"))
                    picture_box=(494,154,884,379)
                else:
                    panels=(((47,183,463,278),.03,.28),((48,278,464,383),.31,.36),
                            ((481,146,899,404),.54,.50))
                    picture_box=(494,172,884,397)
            else:
                panels=(((43,175,441,359),.03,.26,"fade"),((446,234,509,285),.30,.23),
                        ((524,175,926,359),.57,.45,"fade"))
                picture_box=None
            add(example(note,i,j),1.15,panels)
            cursor=elapsed+1.15
            for k,((path,line),length) in enumerate(zip(proposed,lengths)):
                duration=length if k+1<len(lengths) else elapsed+hold-cursor
                accent_at=phrase_onset(checked.get(path.name,[]),TARGETS[i])
                expected_phrase=TARGETS[i] in line["text"].casefold()
                if path.is_file() and expected_phrase:
                    assert accent_at is not None, f"Missing phrase alignment in {path.name}"
                accent=(example(note,i,j,line),accent_at) if accent_at is not None else None
                plain=example(note,i,j,line,highlight=accent is None)
                add(plain,duration,(((40,397,926,517),0,.22,"fade"),),picture_box,accent)
                if path.is_file():
                    audio.append((path,cursor))
                else:
                    missing.add(path.name)
                slots.append({"file":path.name,"start":round(cursor,3),"display_seconds":round(duration,3),"highlight_seconds":round(cursor+accent_at,3) if accent_at is not None else None})
                cursor+=duration
            elapsed=slot+hold
        rep=pickup_dir/note["guideFile"]
        guide_time=max(7.3,(seconds(rep) if rep.is_file() else say_time(note["guide"]))+.6)
        if rep.is_file():
            audio.append((rep,elapsed+.2))
        else:
            missing.add(rep.name)
        slots.append({"file":rep.name,"start":round(elapsed+.2,3),"display_seconds":round(guide_time,3)})
        add(guide(note,i),guide_time,(((65,241,877,257),.07,.32),
                                        ((66,266,908,375),.27,.35,"fade"),
                                        ((49,407,470,489),.55,.34,"fade"),
                                        ((489,407,911,489),.70,.35,"fade")))
        elapsed+=guide_time
        plan.append({"note":note["id"],"start":round(note_at,3),"end":round(elapsed,3),"pickup_cues":slots})

    assets=[e["art"] for n in DATA["notes"] for e in n["examples"]
            if not (EXAMPLE_ART/e["art"]).is_file()]
    if ILLUSTRATED and (missing or assets):
        raise FileNotFoundError(f"Missing example art {assets} or voice {sorted(missing)}")
    DELIVERY.mkdir(parents=True, exist_ok=True)
    picture=encode_picture(folder,staged)
    args=["-i",picture]
    for a,_ in audio:
        args.extend(["-i",a])
    graph=[f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={round(start*1000)}:all=1[a{i}]"
           for i,(_,start) in enumerate(audio,1)]
    voiced=not missing
    delivery_gain = ",volume=8dB,aresample=192000,alimiter=limit=0.72:level=0:latency=1,aresample=48000" if voiced else ""
    graph.append("".join(f"[a{i}]" for i in range(1,len(audio)+1))
                 +f"amix=inputs={len(audio)}:normalize=0,apad=whole_dur={elapsed}{delivery_gain}[sound]")
    mode="voiced" if voiced else "motion"
    preview=DELIVERY/f"notebook-{VERSION}-{mode}.mp4"
    ff(*args,"-filter_complex",";".join(graph),"-map","0:v:0","-map","[sound]",
       "-t",f"{elapsed:.3f}","-c:v","copy","-c:a","aac","-b:a","112k","-movflags","+faststart",preview)
    ff("-i",preview,"-map","0:v:0","-map","0:a:0","-f","null","-")
    if not MASTER:
        assert preview.stat().st_size<50*1024**2
    probe=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-of","json",str(preview)]))
    assert all(abs(float(s["duration"])-elapsed)<.12 for s in probe["streams"]),probe
    with preview.open("rb") as out:
        sha=hashlib.file_digest(out,"sha256").hexdigest()
    evidence={"duration":round(elapsed,3),"draft_note_intervals":plan,"missing_voice":sorted(missing),
              "missing_illustrations":assets,"sha256":sha,"fps":FPS,"animated_stages":len(staged)}
    (DELIVERY/f"{mode}-measurements.json").write_text(json.dumps(evidence,indent=2)+"\n",encoding="utf-8")
    print(f"{elapsed:.1f} s · {len(missing)} pickup slots · {len(assets)} example art placeholders")


def render_quote_patches(folder):
    folder.mkdir(parents=True, exist_ok=True)
    region = scaled((39, 401, 927, 516))
    duration = DATA["stages"]["story"][1] - .70
    for i in (0, 1):
        note = DATA["notes"][i]
        printed = story(note, i, True).crop(region)
        backing = ImageOps.fit(PAPER, (W, H)).crop(region)
        name = folder / f"quote-{i+1:02d}"
        name.mkdir(exist_ok=True)
        for frame in range(round(duration * FPS)):
            phase = ease(frame / FPS / .24)
            Image.blend(backing, printed, phase).save(name / f"{frame:03d}.png")


if __name__=="__main__":
    if args.quote_patches is not None:
        render_quote_patches(args.quote_patches)
    else:
        with TemporaryDirectory() as path:
            render(Path(path))
