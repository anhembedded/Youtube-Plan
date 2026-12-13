"""Give Gemma's mirror gesture a visual and sound accent in both viewings."""
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import json
import re
import subprocess

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
PILOT = HERE.parents[1]
CUTS = HERE.parent / "comic-story-replay"
BASE = CUTS / "pilot01-v230-two-viewings.mp4"
OUT = CUTS / "pilot01-v231-two-viewings.mp4"
SFX = PILOT / "assets/audio/sfx"
START, END, REPLAY = 261, 296, 4231
CLOSE, POP, RETURN = 270, 272, 287
W, H = 854, 480


def run(*args, capture=False):
    return subprocess.run(list(map(str, args)), check=True, capture_output=capture, text=capture).stdout


def ff(*args, capture=False):
    return run("ffmpeg", "-nostdin", "-y", "-hide_banner", *args, capture=capture)


def star(frame, x, y, size, alpha):
    x, y = int(x), int(y)
    delta = np.array([[0,-1],[.27,-.29],[1,0],[.27,.26],[0,1],[-.26,.26],[-1,0],[-.26,-.29]])
    pts = np.int32(delta * size + [x,y])
    layer = frame.copy()
    cv2.fillConvexPoly(layer, pts, (154, 226, 255), cv2.LINE_AA)
    cv2.polylines(layer, [pts], True, (44, 42, 88), 2, cv2.LINE_AA)
    cv2.addWeighted(layer, alpha, frame, 1-alpha, 0, frame)


def shot(path):
    decoder = cv2.VideoCapture(str(BASE))
    decoder.set(cv2.CAP_PROP_POS_FRAMES, REPLAY + START)
    frames = []
    for n in range(START, END+1):
        ok, frame = decoder.read()
        assert ok
        if CLOSE <= n < RETURN:
            # The closer angle follows Gemma's reflected face and both points of the gesture.
            zoom = 1.60 + .043*(n-CLOSE)/(RETURN-CLOSE)
            mat = np.array([[zoom,0,427-zoom*268],[0,zoom,240-zoom*199]],dtype=np.float32)
            frame = cv2.warpAffine(frame, mat, (W,H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            cv2.rectangle(frame, (3,3), (W-4,H-4), (194,224,238), 5, cv2.LINE_AA)
            if POP <= n < POP+6:
                idx = n-POP
                alpha = (1,1,.87,.64,.36,.10)[idx]
                size = (9,14,13,11,10,9)[idx]
                star(frame, 414, 147, size, alpha)
                star(frame, 439, 133, size*.46, alpha*.85)
        frames.append(frame)
    decoder.release()
    # Drop the ghosted last dissolve frame, so the wristwatch gets a clean cut on the beat.
    frames[-2] = frames[-1]
    cmd = ["ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24",
           "-s", "854x480", "-r", "10", "-i", "pipe:0", "-an", "-c:v", "h264_nvenc",
           "-cq", "17", "-b:v", "0", "-pix_fmt", "yuv420p", str(path)]
    subprocess.run(cmd, input=b"".join(f.tobytes() for f in frames[:-1]), check=True)


def mix():
    return [
        "[2:a]atrim=start=0.209:end=0.39,asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo,volume=-4dB,asplit=2[s0][s1]",
        "[3:a]atrim=start=0.085:end=0.42,asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo,volume=-5dB,asplit=2[b0][b1]",
        "[s0]adelay=27200:all=1[star0]", "[s1]adelay=450300:all=1[star1]",
        "[b0]adelay=29030:all=1[bag0]", "[b1]adelay=452130:all=1[bag1]",
        "[0:a][star0][star1][bag0][bag1]amix=inputs=5:duration=first:normalize=0,"
        "aresample=192000,alimiter=limit=0.66:latency=1:level=0,aresample=48000[audio]",
    ]


def assemble(patch, target):
    parts = [(0,0,START),(1,0,END-START),(0,END,REPLAY+START),
             (1,0,END-START),(0,REPLAY+END,7090)]
    graph = [f"[{source}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,setsar=1[v{i}]"
             for i,(source,a,b) in enumerate(parts)]
    graph.append("".join(f"[v{i}]" for i in range(len(parts)))+"concat=n=5:v=1:a=0[video]")
    ff("-v","error","-i",BASE,"-i",patch,"-i",SFX/"opening-star-tap.mp3","-i",SFX/"VA-126_opening-bag-strap.mp3",
       "-filter_complex",";".join(graph+mix()),"-map","[video]","-map","[audio]","-map_chapters","0",
       "-metadata","title=Weekend Plans - Two Story Viewings (v2.31)",
       "-c:v","h264_nvenc","-preset","p6","-rc","vbr","-b:v","410k","-maxrate","520k","-bufsize","950k",
       "-c:a","aac","-b:a","144k","-movflags","+faststart",target)


def validate(path):
    probe=json.loads(run("ffprobe","-v","error","-show_streams","-show_chapters","-of","json",path,capture=True))
    base=json.loads(run("ffprobe","-v","error","-show_chapters","-of","json",BASE,capture=True))
    semantic=lambda data: [(c["start_time"],c["end_time"],c["tags"]["title"]) for c in data["chapters"]]
    video=next(s for s in probe["streams"] if s["codec_type"]=="video")
    assert int(video["nb_frames"]) == 7090 and semantic(probe)==semantic(base)
    assert path.stat().st_size < 50*1024**2
    stats=subprocess.run(["ffmpeg","-nostdin","-hide_banner","-i",str(path),"-vn","-af","ebur128=peak=true",
                          "-f","null","-"],check=True,capture_output=True,text=True).stderr.split("Summary:")[-1]
    loudness=float(re.search(r"I:\s+([-\d.]+) LUFS",stats)[1])
    peak=float(re.search(r"Peak:\s+([-\d.]+) dBFS",stats)[1])
    assert peak<=-1,(loudness,peak)
    ff("-v","error","-i",path,"-map","0:v:0","-map","0:a:0","-f","null","-")
    return loudness,peak


if __name__=="__main__":
    with TemporaryDirectory() as folder:
        patch=Path(folder)/"mirror.mp4"
        shot(patch)
        pending=OUT.with_suffix(".pending.mp4")
        assemble(patch,pending)
        lufs,peak=validate(pending)
        pending.replace(OUT)
    for path,name in [(BASE,"mirror-v230-before.mp4"),(OUT,"mirror-v231-after.mp4")]:
        ff("-v","error","-ss","22.0","-i",path,"-t","12.0","-map","0:v:0","-map","0:a:0",
           "-map_chapters","-1","-map_metadata","-1","-c:v","h264_nvenc","-cq","19","-b:v","0",
           "-c:a","copy","-movflags","+faststart",HERE/name)
    with OUT.open("rb") as video:
        sha=hashlib.file_digest(video,"sha256").hexdigest()
    info={"sha256":sha,"loudness_lufs":lufs,"true_peak_dbtp":peak,"size":OUT.stat().st_size,
          "comic_range":[26.1,29.6],"replay_range":[449.2,452.7],"frames":7090,"chapters":7}
    (HERE/"measurements.json").write_text(json.dumps(info,indent=2)+"\n",encoding="utf-8")
    print(info)
