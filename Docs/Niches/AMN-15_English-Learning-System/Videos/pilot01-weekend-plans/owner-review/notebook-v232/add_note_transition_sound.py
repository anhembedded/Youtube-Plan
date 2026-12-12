"""Put the paper cue on changes of Note, using the actual voiced timeline."""
import hashlib
import json
import re
import subprocess
from argparse import ArgumentParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(parent for parent in HERE.parents if (parent/"tools/vidkit").is_dir())
parser = ArgumentParser(description=__doc__)
parser.add_argument("--illustrated", action="store_true")
parser.add_argument("--master-dir", type=Path, help="Use an already rendered 1080p30 Notebook")
args = parser.parse_args()
ILLUSTRATED = args.illustrated or args.master_dir is not None
VERSION = "v233" if ILLUSTRATED else "v232"
DELIVERY = args.master_dir or (HERE.parent / "notebook-v233" if ILLUSTRATED else HERE)
SOURCE = DELIVERY/f"notebook-{VERSION}-voiced.mp4"
OUTPUT = DELIVERY/f"notebook-{VERSION}-voiced-cues.mp4"
PAPER = ROOT/"Docs/Resources/Audio/SFX/SFX-28_paper-rustle.mp3"


def run(*args):
    return subprocess.run(list(map(str,args)),capture_output=True,text=True,check=True)


def video_hash(path):
    return run("ffmpeg","-v","error","-i",path,"-map","0:v:0","-c:v","copy","-f","hash","-hash","sha256","-").stdout


def frame_count(path):
    return run("ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=nb_frames",
               "-of","csv=p=0",path).stdout.strip()


def levels(path):
    log=run("ffmpeg","-hide_banner","-i",path,"-vn","-af","ebur128=peak=true","-f","null","-").stderr
    stat=log.split("Summary:")[-1]
    return float(re.search(r"I:\s+([-\d.]+) LUFS",stat)[1]),float(re.search(r"Peak:\s+([-\d.]+) dBFS",stat)[1])


def local_peak(path, start):
    output=run("ffmpeg","-hide_banner","-ss",f"{start:.3f}","-i",path,"-t","0.52","-vn",
               "-af","volumedetect","-f","null","-").stderr
    return float(re.search(r"max_volume:\s+([-\d.]+) dB",output)[1])


def main():
    metadata=json.loads((DELIVERY/"voiced-measurements.json").read_text(encoding="utf-8"))
    notes=metadata["draft_note_intervals"]
    marks=[(note["note"], round((note["start"]+.07)*1000)) for note in notes[1:]]
    assert len(marks)==4 and not metadata["missing_voice"]
    graph=["[1:a]atrim=start=1.41:end=1.86,asetpts=PTS-STARTPTS,aresample=48000,"
           "aformat=channel_layouts=stereo,highpass=f=180,volume=11dB,"
           "afade=t=in:d=0.016,afade=t=out:st=0.35:d=0.10,asplit=4[c0][c1][c2][c3]"]
    graph += [f"[c{i}]adelay={ms}:all=1[p{i}]" for i,(_,ms) in enumerate(marks)]
    graph.append("[0:a][p0][p1][p2][p3]amix=inputs=5:normalize=0:duration=first[a]")
    pending=OUTPUT.with_suffix(".pending.mp4")
    run("ffmpeg","-v","error","-nostdin","-y","-i",SOURCE,"-i",PAPER,
        "-filter_complex",";".join(graph),"-map","0:v:0","-map","[a]",
        "-c:v","copy","-c:a","aac","-b:a","144k","-movflags","+faststart",pending)
    assert video_hash(SOURCE)==video_hash(pending)
    assert frame_count(SOURCE)==frame_count(pending)
    lufs, peak=levels(pending)
    assert peak<=-1,(lufs,peak)
    events=[]
    for note,start_ms in marks:
        before=local_peak(SOURCE,start_ms/1000)
        after=local_peak(pending,start_ms/1000)
        assert after>=before+7,(note,before,after)
        events.append({"incoming_note":note,"cue_start":start_ms/1000,
                       "before_peak_dbfs":before,"after_peak_dbfs":after})
    run("ffmpeg","-v","error","-i",pending,"-map","0:v:0","-map","0:a:0","-f","null","-")
    pending.replace(OUTPUT)
    with OUTPUT.open("rb") as handle:
        sha=hashlib.file_digest(handle,"sha256").hexdigest()
    info={"sha256":sha,"video_identical_to_voiced":True,"source":PAPER.relative_to(ROOT).as_posix(),
          "transitions":events,"loudness_lufs":lufs,"true_peak_dbtp":peak}
    (DELIVERY/"note-cue-measurements.json").write_text(json.dumps(info,indent=2)+"\n",encoding="utf-8")
    print(info)


if __name__=="__main__":
    main()
