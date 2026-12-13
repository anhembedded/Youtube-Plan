"""Assemble the latest episode review with the revised Notebook and verify its map."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
PILOT = HERE.parents[1]
REVIEW = HERE.parent / "comic-story-replay"
BASE = REVIEW / "pilot01-v231-two-viewings.mp4"
ILLUSTRATED = "--illustrated" in sys.argv
VERSION = "v233" if ILLUSTRATED else "v232"
DELIVERY = HERE.parent / "notebook-v233" if ILLUSTRATED else HERE
NOTEBOOK = DELIVERY / f"notebook-{VERSION}-voiced-cues.mp4"
OUT = REVIEW / f"pilot01-{VERSION}-notebook-full-review.mp4"


def cmd(*args):
    return subprocess.run(list(map(str,args)),check=True,capture_output=True,text=True)


def probe(path):
    return json.loads(cmd("ffprobe","-v","error","-show_chapters","-show_streams","-show_format","-of","json",path).stdout)


def existing_metadata():
    base, chapter = probe(BASE), probe(NOTEBOOK)
    chapters=base["chapters"]
    assert len(chapters)==7 and chapters[1]["tags"]["title"]=="The Corner Notebook"
    start=round(float(chapters[1]["start_time"])*1000)
    end=round(float(chapters[1]["end_time"])*1000)
    total=round(float(chapters[-1]["end_time"])*1000)
    duration=round(float(chapter["format"]["duration"])*1000)
    return chapters,start,end,total,duration


def write_chapters(path,chapters,shift):
    text=[";FFMETADATA1",f"title=Weekend Plans - {VERSION} Notebook full review"]
    times=[]
    for i,chapter in enumerate(chapters):
        start=round(float(chapter["start_time"])*1000)+(shift if i>=2 else 0)
        end=round(float(chapter["end_time"])*1000)+(shift if i>=1 else 0)
        title=chapter["tags"]["title"]
        text.extend(["[CHAPTER]","TIMEBASE=1/1000",f"START={start}",f"END={end}",f"title={title}"])
        times.append({"name":title,"start":start/1000,"end":end/1000})
    path.write_text("\n".join(text)+"\n",encoding="utf-8")
    return times


def build():
    source_spec=json.loads((HERE/"notebook-cues.json").read_text(encoding="utf-8-sig"))
    artworks=[ex["art"] for note in source_spec["notes"] for ex in note["examples"]]
    missing=[f for f in artworks if not (PILOT/"assets/images"/f"notebook-{VERSION}"/f).is_file()]
    if ILLUSTRATED:
        proof=json.loads((DELIVERY/"voiced-measurements.json").read_text(encoding="utf-8"))
        if missing or proof["missing_illustrations"] or proof["missing_voice"]:
            raise ValueError("Full assembly requires all illustrated examples and voiced pickups")
    chapters,start,end,total,duration=existing_metadata()
    shift=duration-(end-start)
    ranges=[(0,0,start),(1,0,duration),(0,end,total)]
    filters=[]
    for i,(source,a,b) in enumerate(ranges):
        selection=f"start={a/1000:.3f}:end={b/1000:.3f}"
        filters.extend([
            f"[{source}:v]trim={selection},setpts=PTS-STARTPTS,fps=24,"
            f"scale=960:540:flags=lanczos,setsar=1,format=yuv420p[v{i}]",
            f"[{source}:a]atrim={selection},asetpts=PTS-STARTPTS,aresample=48000,"
            f"aformat=channel_layouts=stereo[a{i}]",
        ])
    filters.extend([
        "[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[video][mix]",
        "[mix]aresample=192000,alimiter=limit=0.62:level=0:latency=1,aresample=48000,volume=-0.7dB[audio]",
    ])
    pending=OUT.with_suffix(".pending.mp4")
    with TemporaryDirectory() as folder:
        metadata=Path(folder)/"chapter-map.ffmeta"
        times=write_chapters(metadata,chapters,shift)
        cmd("ffmpeg","-nostdin","-v","error","-y","-i",BASE,"-i",NOTEBOOK,"-i",metadata,
            "-filter_complex_threads","2","-filter_complex",";".join(filters),
            "-map","[video]","-map","[audio]","-map_metadata","2","-map_chapters","2",
            "-c:v","h264_nvenc","-preset","p6","-rc","vbr","-b:v","365k","-maxrate","490k","-bufsize","900k",
            "-c:a","aac","-b:a","128k","-movflags","+faststart",pending)
    decoded=probe(pending)
    video=next(s for s in decoded["streams"] if s["codec_type"]=="video")
    actual=[{"name":c["tags"]["title"],"start":float(c["start_time"]),"end":float(c["end_time"])} for c in decoded["chapters"]]
    assert actual==times,(actual,times)
    assert (video["width"],video["height"],video["r_frame_rate"])==(960,540,"24/1")
    assert abs(float(video["duration"])-(total+shift)/1000)<.06
    assert pending.stat().st_size<50*1024**2
    cmd("ffmpeg","-nostdin","-v","error","-i",pending,"-map","0:v:0","-map","0:a:0","-f","null","-")
    stats=cmd("ffmpeg","-nostdin","-hide_banner","-i",pending,"-vn","-af","ebur128=peak=true","-f","null","-").stderr.split("Summary:")[-1]
    loudness=float(re.search(r"I:\s+([-\d.]+) LUFS",stats)[1])
    peak=float(re.search(r"Peak:\s+([-\d.]+) dBFS",stats)[1])
    assert peak<=-1.0 and -17<=loudness<=-13,(loudness,peak)
    pending.replace(OUT)
    result={"missing_artwork":missing,"chapters":times,"picture_duration_seconds":float(video["duration"]),
            "frames":int(video["nb_frames"]),"audio_loudness_lufs":loudness,"audio_true_peak_dbtp":peak,
            "size":OUT.stat().st_size,"replay_story_at":418.1+5+shift/1000}
    with OUT.open("rb") as file:
        result["sha256"]=hashlib.file_digest(file,"sha256").hexdigest()
    (DELIVERY/"full-review-measurements.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(result,flush=True)


if __name__=="__main__":
    build()
