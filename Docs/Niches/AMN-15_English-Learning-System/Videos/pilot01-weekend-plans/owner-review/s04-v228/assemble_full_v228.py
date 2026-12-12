"""Put the reviewed S04 pictures into both passes without touching the audio."""
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPLAY = HERE.parent / "comic-story-replay"
BASE = REPLAY / "pilot01-v227-two-viewings.mp4"
OUT = REPLAY / "pilot01-v228-two-viewings.mp4"
COMIC = HERE / "s04-v228-comic.mp4"
CLEAN = HERE / "s04-v228-cinematic.mp4"

# Frame ranges at 10 fps. Replay starts at frame 4231; add the same 580-frame offset.
PARTS = [(0, 0, 580), (1, 0, 180), (0, 760, 4811), (2, 0, 180), (0, 4991, 7090)]


def inspect(path):
    return json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_chapters", "-show_streams", "-of", "json", str(path),
    ]))


def audio_digest(path):
    return subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", str(path), "-map", "0:a:0", "-c:a", "pcm_s16le",
        "-f", "hash", "-hash", "sha256", "-",
    ], text=True).strip().split("=")[-1]


def build():
    count = sum(end - start for _, start, end in PARTS)
    assert count == 7090
    pending = OUT.with_suffix(".pending.mp4")
    inputs = [item for file in (BASE, COMIC, CLEAN) for item in ("-i", str(file))]
    filters = [
        f"[{source}:v]trim=start_frame={start}:end_frame={end},setpts=PTS-STARTPTS,"
        f"setsar=1,format=yuv420p[v{i}]"
        for i, (source, start, end) in enumerate(PARTS)
    ]
    filters.append("".join(f"[v{i}]" for i in range(len(PARTS))) + f"concat=n={len(PARTS)}:v=1:a=0[v]")
    subprocess.run([
        "ffmpeg", "-v", "error", "-nostdin", "-y", *inputs,
        "-filter_complex", ";".join(filters), "-map", "[v]", "-map", "0:a:0",
        "-map_metadata", "0", "-map_chapters", "0", "-metadata", "title=Weekend Plans - Two Story Viewings (v2.28)",
        "-c:v", "h264_nvenc", "-preset", "p6", "-tune", "hq", "-rc", "vbr",
        "-b:v", "430k", "-maxrate", "550k", "-bufsize", "950k", "-c:a", "copy",
        "-movflags", "+faststart", str(pending),
    ], check=True)
    original, current = inspect(BASE), inspect(pending)
    video = next(stream for stream in current["streams"] if stream["codec_type"] == "video")
    assert int(video["nb_frames"]) == count
    assert (video["width"], video["height"], video["r_frame_rate"]) == (854, 480, "10/1")
    assert current["chapters"] == original["chapters"]
    digest = audio_digest(pending)
    assert digest == audio_digest(BASE), "Decoded audio differs from v2.27"
    assert pending.stat().st_size < 50 * 1024**2
    subprocess.run([
        "ffmpeg", "-v", "error", "-nostdin", "-i", str(pending), "-map", "0:v:0",
        "-map", "0:a:0", "-f", "null", "-",
    ], check=True)
    pending.replace(OUT)
    evidence = {
        "sha256": hashlib.file_digest(OUT.open("rb"), "sha256").hexdigest(),
        "video_frames": count,
        "duration_seconds": float(video["duration"]),
        "bytes": OUT.stat().st_size,
        "audio_sha256_equal_to_v227": digest,
        "comic_patch_seconds": [58, 76],
        "replay_patch_seconds": [481.1, 499.1],
        "chapters": len(current["chapters"]),
    }
    (HERE / "full-cut-measurements.json").write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    print(evidence, flush=True)


if __name__ == "__main__":
    build()
