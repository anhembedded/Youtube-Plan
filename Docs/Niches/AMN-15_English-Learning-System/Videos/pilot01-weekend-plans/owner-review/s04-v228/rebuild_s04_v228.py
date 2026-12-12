"""Build and compare the episode's S04 performance around 01:02."""
from __future__ import annotations
import json
import subprocess
from tempfile import TemporaryDirectory
from pathlib import Path

REVIEW = Path(__file__).resolve().parent
PILOT = REVIEW.parents[1]
ROOT = next(path for path in PILOT.parents if (path / "tools/vidkit").is_dir())
EN = PILOT / "long/en"
PREV = PILOT / "owner-review/comic-story-replay"
ART = PILOT / "assets/images/s04-v228"
MASTER = PREV / "pilot01-v227-story-master.mp4"
BASELINE = PREV / "pilot01-v227-two-viewings.mp4"
CLEAN = REVIEW / "s04-v228-cinematic.mp4"
BEFORE = REVIEW / "s04-v227-before.mp4"
AFTER = REVIEW / "s04-v228-comic.mp4"
PROJECT = EN / "produce/VP-038_s04-sofa-performance"
SCOPE = 18.0
START = 58.0


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-hide_banner", "-loglevel", "error", *map(str, args[:-1]), "-map_chapters", "-1", "-map_metadata", "-1", str(args[-1])], check=True)


def master(audio):
    filters = []
    names = []
    # Hold the hair match for 0.8 s, then let the pajama reveal read in a wide.
    # On the middle cuts, use progressively quieter registered character poses.
    def part(source, start, duration, hold=False, crop=""):
        name = f"v{len(names)}"
        grab = f"trim=start={start:.3f}:duration={.1 if hold else duration:.3f},setpts=PTS-STARTPTS"
        settle = f",tpad=stop_mode=clone:stop_duration={duration},trim=duration={duration}" if hold else ""
        filters.append(
            f"[{source}:v]{grab},fps=10{crop},scale=854:480:flags=lanczos,setsar=1,format=yuv420p{settle},settb=1/10[{name}]"
        )
        names.append(name)
        return name

    part(0, 58, 4.1)
    part(0, 62.5, .8, True)
    part(0, 62.6, 1.4)
    part(1, 0, 2.1, True, ",crop=1376:774:258:22")
    part(2, 0, 3.4, True)
    # Dissolve to the actual rain shot after the spoken thought has landed.
    close = part(0, 62.5, 3.5, True)
    rain_hold = part(0, 73.3, .3, True)
    rain = part(0, 73.3, 2.7)
    filters.append(f"[{rain_hold}][{rain}]concat=n=2:v=1:a=0,settb=1/10[rain]")
    filters.append(f"[{close}][rain]xfade=transition=fade:duration=0.3:offset=3.2[window]")
    prefix = "".join(f"[{name}]" for name in names[:-3])
    filters.append(f"{prefix}[window]concat=n={len(names)-2}:v=1:a=0[video]")
    # Common, pre-mixed story audio, deliberately unedited across the comparison.
    ffmpeg("-ss", START, "-i", BASELINE, "-t", SCOPE, "-map", "0:a:0",
           "-c:a", "copy", audio)
    ffmpeg("-i", MASTER, "-loop", 1, "-framerate", 10, "-i", ART / "VA-842_s04-gemma-tv-laugh.png",
           "-loop", 1, "-framerate", 10, "-i", ART / "VA-843_s04-gemma-settles.png", "-i", audio,
           "-filter_complex_threads", 2, "-filter_complex", ";".join(filters),
           "-map", "[video]", "-map", "3:a:0", "-t", SCOPE, "-c:v", "h264_nvenc", "-cq", 18,
           "-b:v", 0, "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", CLEAN)
    ffmpeg("-ss", START, "-i", BASELINE, "-i", audio,
           "-t", SCOPE, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "h264_nvenc", "-cq", 18,
           "-b:v", 0, "-c:a", "copy", "-movflags", "+faststart", BEFORE)


def comic_project():
    timeline = json.loads((EN / "timeline.story-comic-v227.json").read_text(encoding="utf-8"))
    bubble = next(c for c in timeline["tracks"][2]["clips"] if c["id"] == "B012")
    bubble.update(start=11.85, end=14.541)
    bubble["layer"]["box_ratio"] = [.050, .085, .421, .337]
    plate = timeline["tracks"][0]["clips"][0]
    plate["duration"] = SCOPE
    plate["layer"]["span"] = [0, SCOPE]
    cue = timeline["tracks"][1]["clips"][0]
    cue.update(audio="../../assets/audio/lines/final-pacing/FP01.mp3", start=11.85,
               text="You know what? This isn't so bad.")
    timeline["tracks"][2]["clips"] = [bubble]
    timeline["clips"]["STORY"] = "../../owner-review/s04-v228/s04-v228-cinematic.mp4"
    timeline["comment"] = "S04 excerpt, 00:58–01:16 from Pilot v2.27. Only B012 native FX, for the Comic preview."
    used_paper = bubble["layer"]["picture"]
    timeline["pictures"] = {used_paper: timeline["pictures"][used_paper]}
    (EN / "timeline.s04-sofa-v228.json").write_text(json.dumps(timeline, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    PROJECT.mkdir(exist_ok=True)
    cfg = json.loads((EN / "produce/VP-037_story-comic-review-fixes/project.json").read_text(encoding="utf-8"))
    cfg.update(id="VP-038", name="pilot01-s04-comic-v228")
    cfg["inputs"]["timeline"] = "../../timeline.s04-sofa-v228.json"
    (PROJECT / "project.json").write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")
    register = PILOT / "asset-register-long-en.md"
    if "| VA-842 |" not in register.read_text(encoding="utf-8"):
        with register.open("a", encoding="utf-8") as handle:
            handle.write(
                "\n| VA-842 | `assets/images/s04-v228/VA-842_s04-gemma-tv-laugh.png` | Native ImageGen edit. Sofa TV laugh, matching VA-285 and BP-14. | In-house review | 2026-12-12 |\n"
                "| VA-843 | `assets/images/s04-v228/VA-843_s04-gemma-settles.png` | Native ImageGen edit. Quiet exhale with chopsticks on bowl. | In-house review | 2026-12-12 |\n"
                "| VA-844 | `owner-review/s04-v228/s04-v228-cinematic.mp4` | S04 v2.28 clean review excerpt, tracks for both passes. | In-house review | 2026-12-12 |\n"
            )


def build_comparison(audio):
    master(audio)
    comic_project()
    subprocess.run(["python", "-m", "vidkit", "video-build", str(PROJECT), "--lint-only"], cwd=ROOT / "tools/vidkit", check=True)
    subprocess.run(["python", "-m", "vidkit", "video-build", str(PROJECT), "--workers", "1"], cwd=ROOT / "tools/vidkit", check=True)
    # Use only Vidkit video. Its anchor take is just for previewing cue alignment.
    ffmpeg("-i", PROJECT / "build/pilot01-s04-comic-v228.mkv", "-i", audio, "-t", SCOPE,
           "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", "-movflags", "+faststart", AFTER)
    for clip in (BEFORE, AFTER, CLEAN):
        ffmpeg("-i", clip, "-map", "0:v:0", "-map", "0:a:0", "-f", "null", "-")


if __name__ == "__main__":
    with TemporaryDirectory() as work:
        build_comparison(Path(work) / "shared-audio.m4a")
