"""Place the existing Jessica chuckle on the S04 TV reaction in both viewings."""
from pathlib import Path
import hashlib
import json
import re
import subprocess


HERE = Path(__file__).resolve().parent
PILOT = HERE.parents[1]
REVIEW = HERE.parent / "comic-story-replay"
BASE = REVIEW / "pilot01-v228-two-viewings.mp4"
OUT = REVIEW / "pilot01-v229-two-viewings.mp4"
TAKE = PILOT / "assets/audio/lines/T25_gemma_end_laugh.mp3"
CUES_MS = (64430, 487530)


def ffmpeg(*args, **options):
    return subprocess.run(["ffmpeg", "-nostdin", "-y", "-hide_banner", *map(str, args)], check=True, **options)


def audio_filter():
    cue = (
        "[1:a]atrim=start=0.09:end=0.66,asetpts=PTS-STARTPTS,aresample=48000,"
        "aformat=channel_layouts=stereo,highpass=f=90,volume=4dB,"
        "afade=t=in:d=0.025,afade=t=out:st=0.49:d=0.08,asplit=2[c0][c1]"
    )
    offsets = [f"[c{i}]adelay={offset}:all=1[d{i}]" for i, offset in enumerate(CUES_MS)]
    return ";".join([cue, *offsets, "[0:a][d0][d1]amix=inputs=3:duration=first:normalize=0,aresample=192000,alimiter=limit=0.66:level=0:latency=1,aresample=48000[mix]"])


def stream_hash(path):
    return ffmpeg("-v", "error", "-i", path, "-map", "0:v:0", "-c:v", "copy",
                  "-f", "hash", "-hash", "sha256", "-", capture_output=True, text=True).stdout.strip()


def report(path):
    result = ffmpeg("-i", path, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-",
                    capture_output=True, text=True).stderr
    measured = result[result.rindex("Summary:"):]
    loudness = float(re.search(r"I:\s+([-\d.]+) LUFS", measured)[1])
    peak = float(re.search(r"Peak:\s+([-\d.]+) dBFS", measured)[1])
    return loudness, peak


def chapters(path):
    entries = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_chapters", "-of", "json", str(path)
    ]))["chapters"]
    return [(c["start_time"], c["end_time"], c["tags"]["title"]) for c in entries]


def main():
    pending = OUT.with_suffix(".pending.mp4")
    ffmpeg("-v", "error", "-i", BASE, "-i", TAKE, "-filter_complex", audio_filter(),
           "-map", "0:v:0", "-map", "[mix]", "-map_metadata", "0", "-map_chapters", "0",
           "-metadata", "title=Weekend Plans - Two Story Viewings (v2.29)",
           "-c:v", "copy", "-c:a", "aac", "-b:a", "144k", "-movflags", "+faststart", pending)
    loudness, peak = report(pending)
    assert peak <= -1.0, (loudness, peak)
    assert stream_hash(pending) == stream_hash(BASE)
    assert chapters(pending) == chapters(BASE)
    assert pending.stat().st_size < 50 * 1024**2
    pending.replace(OUT)
    # Both samples start at 00:58. Re-encode their picture for a frame-accurate excerpt.
    for path, label in [(BASE, "before"), (OUT, "after")]:
        ffmpeg("-v", "error", "-ss", 58, "-i", path, "-t", 18, "-map", "0:v:0", "-map", "0:a:0",
               "-map_chapters", "-1", "-map_metadata", "-1", "-c:v", "h264_nvenc", "-cq", "18",
               "-b:v", 0, "-c:a", "copy", "-movflags", "+faststart", HERE / f"s04-laugh-{label}.mp4")
    with OUT.open("rb") as source:
        sha = hashlib.file_digest(source, "sha256").hexdigest()
    evidence = {"sha256": sha, "loudness_lufs": loudness, "true_peak_dbtp": peak,
                "cue_seconds": [t/1000 for t in CUES_MS], "identical_video_packets_to_v228": True}
    (HERE / "laugh-mix-measurements.json").write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    print(evidence)


if __name__ == "__main__":
    main()
