"""Shot-aware motion pass over Pilot 01. Preserve the v2.29 edit and audio."""
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
PILOT = HERE.parents[1]
ROOT = next(path for path in PILOT.parents if (path / "tools/vidkit").is_dir())
EN = PILOT / "long/en"
REVIEW = HERE.parent / "comic-story-replay"
BASE = REVIEW / "pilot01-v229-two-viewings.mp4"
OUT = REVIEW / "pilot01-v230-two-viewings.mp4"
MASTER = HERE / "pilot01-v230-story-camera.mp4"
PROJECT = EN / "produce/VP-039_story-camera-pass"
WIDTH, HEIGHT, FPS = 854, 480, 10
STORY = 2265
REPLAY = 4231
TOTAL = 7090

# Absolute ranges in the clean story's clock. These beats take priority over the
# shot detector. z is max crop; the focal point is where the camera settles.
DIRECTED = [
    (0, 6.2, "keep", 0, .5, .5, "Opening location and entrance already choreographed"),
    (6.2, 32.3, "push", .017, .51, .47, "Try-on montage, match action and protect paper gutters"),
    (32.3, 39.9, "push", .015, .66, .48, "Phone connection and Cap's laptop"),
    (39.9, 43.0, "drift", .014, .52, .50, "Keep both sides of the call readable"),
    (43.0, 56.9, "push", .029, .55, .45, "Close in gently on Gemma's disappointment and new idea"),
    (56.9, 62.1, "panels", .010, .50, .50, "Three-step cooking page, preserve timed reveals"),
    (62.1, 62.9, "push", .021, .74, .42, "Recognize the same elaborate updo"),
    (62.9, 64.3, "pull", .036, .71, .51, "Open out to reveal pajamas and the ramen bowl"),
    (64.3, 66.4, "push", .043, .73, .38, "Follow Gemma's TV laugh"),
    (66.4, 69.8, "pull", .023, .69, .52, "Settle back as her shoulders drop and the chopsticks rest"),
    (69.8, 73.0, "push", .026, .73, .46, "Small move toward the self-talk, before the window"),
    (73.0, 77.2, "keep", 0, .5, .5, "Preserve the rainy window and dawn transition"),
    (77.2, 82.8, "drift", .020, .70, .50, "Leo at the door into the café"),
    (82.8, 87.9, "push", .021, .57, .56, "Gemma's attention travels to the cup"),
    (87.9, 107.5, "push", .027, .50, .49, "Café conversation; preserve both eye lines"),
    (107.5, 118.4, "panels", .011, .54, .48, "Checklist and faces share the page"),
    (118.4, 125.4, "push", .028, .49, .44, "Cap's deadpan; leave his response room"),
    (125.4, 134.1, "drift", .021, .53, .48, "Conversation starts to relax"),
    (134.1, 140.8, "panels", .012, .50, .50, "Street, footsteps, gallery arrival"),
    (140.8, 146.5, "push", .014, .50, .46, "Give CLOSED and the reaction time to register"),
    (146.5, 167.2, "drift", .023, .52, .47, "Follow the look to the market"),
    (167.2, 172.1, "push", .022, .60, .54, "Lead through the street into the stalls"),
    (172.1, 182.8, "push", .028, .61, .55, "Cups and dry joke at the ceramics stall"),
    (182.8, 196.3, "drift", .023, .57, .50, "Discover the poster and then the people"),
    (196.3, 226.5, "drift", .028, .58, .51, "Walk with Gemma and Cap into the close"),
]

# Keep all teaching text pixels as authored. Bounds are normalized matte zones;
# the motion drops to zero before the outside edge of each artwork region.
LEARNING = [
    (2265, 3100, "Notebook Polaroid", (.690, .113, .912, .453), .051, 112),
    (3100, 3843, "Recall art over fixed paper prompt", (0, 0, 1, .724), .036, 94),
    (3843, 4136, "Your Turn art over response area", (0, 0, 1, .685), .032, 100),
    (4136, 4231, "Replay title upper picture", (0, 0, 1, .734), .041, 95),
    (6496, 6725, "Takeaways Polaroid", (.081, .295, .355, .729), .051, 130),
    (6725, 6798, "Café farewell art", (0, 0, 1, 1), .032, 92),
    (6798, 6970, "Outro upper café behind pose swaps", (0, 0, 1, .475), .026, 132),
    (6970, 7090, "End Screen table under CTA and platform zone", (0, .65, 1, 1), .034, 132),
]


def run(*args, capture=False):
    return subprocess.run(list(map(str, args)), check=True, capture_output=capture, text=capture)


def lowres():
    cap = cv2.VideoCapture(str(BASE))
    images = []
    while True:
        good, frame = cap.read()
        if not good:
            break
        images.append(cv2.resize(frame, (112, 64), interpolation=cv2.INTER_AREA))
    cap.release()
    assert len(images) == TOTAL
    return np.asarray(images, dtype=np.int16)


def ease(value):
    return value * value * (3 - 2 * value)


def boundary_frames(shots, differences):
    """Use centers for fast art cuts, leaving multi-frame blends coherent."""
    hits = np.flatnonzero(differences > 8.5) + 1
    groups = np.split(hits, np.flatnonzero(np.diff(hits) > 2) + 1)
    for group in groups:
        if not len(group):
            continue
        if any(abs(group[0] - fixed) <= 2 for fixed in shots):
            continue
        strongest = int(max(group, key=lambda n: differences[n-1]))
        if len(group) < 3:
            shots.add(strongest)
        else:
            shots.update((int(group[0]), int(group[-1] + 1)))
    return sorted(shots)


def design_story(source):
    difference = np.abs(np.diff(source, axis=0)).mean(axis=(1, 2, 3))
    authored = [(round(a*FPS), round(b*FPS), mode, amount, x, y, note)
                for a,b,mode,amount,x,y,note in DIRECTED]
    boundaries = boundary_frames({0, STORY, *(r[0] for r in authored)}, difference)
    matrix = []
    records = []
    for start, stop in zip(boundaries, boundaries[1:]):
        _, _, mode, amount, x, y, intent = next(r for r in authored if r[0] <= start < r[1])
        count = stop-start
        native = float(np.median(difference[start:stop-1])) if count > 1 else 0.0
        planned = mode
        if mode != "keep" and (count < 3 or native > 2.2):
            mode = "keep"
        # Very short beats get proportionally less travel.
        amount *= min(1.0, .42 + .58 * count/18)
        for i in range(count):
            u = ease(i/max(1, count-1))
            if mode == "keep":
                z, fx, fy = 0, x, y
            elif mode == "pull":
                z, fx, fy = amount*(1-.93*u), x, y
            elif mode == "drift":
                z, fx, fy = amount*(.62+.38*u), x-.24+.37*u, y-.07+.14*u
            elif mode == "panels":
                z, fx, fy = amount*(.22+.78*u), x, y
            else:
                z, fx, fy = amount*(.07+.93*u), x, y
            # Let the intentional dissolve begin on its original registration.
            if 698 <= start < 730 and i >= count-5:
                z *= (count-i-1)/4
            matrix.append((z, fx, fy))
        records.append(dict(start=start/FPS, end=stop/FPS, mode=mode, planned_mode=planned,
                            crop_percent=round(100*amount,2) if mode != "keep" else 0,
                            align_delta=round(native,3), intent=intent))
    assert len(matrix) == STORY
    return matrix, records


def affine(frame, z, x, y):
    if z == 0:
        return frame
    mat = np.array([[1+z, 0, -z*WIDTH*x], [0, 1+z, -z*HEIGHT*y]], dtype=np.float32)
    return cv2.warpAffine(frame, mat, (WIDTH, HEIGHT), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def matte(bounds):
    left, top, right, bottom = bounds
    yy, xx = np.ogrid[:HEIGHT, :WIDTH]
    sx = np.clip(np.minimum(xx/WIDTH-left, right-xx/WIDTH)/.027, 0, 1)
    sy = np.clip(np.minimum(yy/HEIGHT-top, bottom-yy/HEIGHT)/.034, 0, 1)
    return (ease(sx)*ease(sy))[..., None].astype(np.float32)


def encode_frames(path, frames, *, rate=None, audio_base=False):
    cmd = ["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "rawvideo",
           "-pix_fmt", "bgr24", "-s", f"{WIDTH}x{HEIGHT}", "-r", str(FPS), "-i", "pipe:0"]
    if audio_base:
        cmd += ["-i", str(BASE), "-map", "0:v:0", "-map", "1:a:0", "-map_chapters", "1",
                "-map_metadata", "1", "-metadata", "title=Weekend Plans - Two Story Viewings (v2.30)", "-c:a", "copy"]
    cmd += ["-c:v", "h264_nvenc", "-preset", "p5", "-pix_fmt", "yuv420p"]
    cmd += ["-rc", "vbr", "-b:v", rate, "-maxrate", "520k", "-bufsize", "950k"] if rate else ["-cq", "18", "-b:v", "0"]
    cmd += ["-movflags", "+faststart", str(path)]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as encoder:
        for frame in frames:
            encoder.stdin.write(frame.tobytes())
        encoder.stdin.close()
        code = encoder.wait()
        if code:
            raise subprocess.CalledProcessError(code, cmd)


def next_frame(cap):
    ok, frame = cap.read()
    assert ok, "Unexpected end of picture stream"
    return frame


def story_frames(keys):
    cap = cv2.VideoCapture(str(BASE))
    cap.set(cv2.CAP_PROP_POS_FRAMES, REPLAY)
    try:
        for key in keys:
            yield affine(next_frame(cap), *key)
    finally:
        cap.release()


def author_project():
    model = json.loads((EN / "timeline.story-comic-v227.json").read_text(encoding="utf-8"))
    prior = json.loads((EN / "timeline.s04-sofa-v228.json").read_text(encoding="utf-8"))
    from_preview = prior["tracks"][2]["clips"][0]["layer"]
    s04 = next(c for c in model["tracks"][2]["clips"] if c["id"] == "B012")
    s04["layer"] = from_preview
    model["clips"]["STORY"] = "../../owner-review/camera-v230/pilot01-v230-story-camera.mp4"
    model["comment"] = "v2.30 shared story picture with directed camera motion, then native Comic lettering."
    (EN / "timeline.story-comic-v230.json").write_text(json.dumps(model, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    PROJECT.mkdir(exist_ok=True)
    cfg = json.loads((EN / "produce/VP-037_story-comic-review-fixes/project.json").read_text(encoding="utf-8"))
    cfg.update(id="VP-039", name="pilot01-story-comic-v230")
    cfg["inputs"]["timeline"] = "../../timeline.story-comic-v230.json"
    (PROJECT / "project.json").write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")
    register = PILOT / "asset-register-long-en.md"
    if "| VA-845 |" not in register.read_text(encoding="utf-8"):
        with register.open("a", encoding="utf-8") as output:
            output.write("\n| VA-845 | `owner-review/camera-v230/pilot01-v230-story-camera.mp4` | Shared v2.30 picture master from the v2.29 Cinematic pass, with authored camera and preserved edit. | In-house review | 2026-12-12 |\n")


def release_frames(comic):
    raw = cv2.VideoCapture(str(BASE))
    clean = cv2.VideoCapture(str(MASTER))
    lettering = cv2.VideoCapture(str(comic))
    masks = [
        (a, b, matte(bounds), amount, period, (bounds[0]+bounds[2])/2, (bounds[1]+bounds[3])/2)
        for a, b, _, bounds, amount, period in LEARNING
    ]
    kept = None
    try:
        for i in range(TOTAL):
            frame = next_frame(raw)
            if i < STORY:
                yield next_frame(lettering)
            elif REPLAY <= i < REPLAY+STORY:
                yield next_frame(clean)
            else:
                if kept is None or not (kept[0] <= i < kept[1]):
                    kept = next(r for r in masks if r[0] <= i < r[1])
                start, _, blend, amount, period, x, y = kept
                # Slow changes in picture composition; text and fixed paper state remain exact.
                u = (i-start) / period
                ramp = .5 - .5*np.cos(u*np.pi)
                transformed = affine(frame, amount*(.1+.9*ramp), x+.15-.27*ramp, y-.08+.13*ramp)
                yield cv2.blendLinear(transformed, frame, blend[...,0], 1-blend[...,0])
    finally:
        for cap in (raw, clean, lettering):
            cap.release()


def audio_digest(cut):
    return run("ffmpeg", "-v", "error", "-i", cut, "-map", "0:a:0", "-c:a", "pcm_s16le",
               "-f", "hash", "-hash", "sha256", "-", capture=True).stdout.strip()


def verify(delivery, shots):
    result = json.loads(run("ffprobe", "-v", "error", "-show_chapters", "-show_streams", "-of", "json",
                            delivery, capture=True).stdout)
    picture = next(s for s in result["streams"] if s["codec_type"] == "video")
    assert int(picture["nb_frames"]) == TOTAL and len(result["chapters"]) == 7
    assert [round(float(c["start_time"])*FPS) for c in result["chapters"]] == [0,2265,3100,3843,4136,6496,6798]
    assert audio_digest(delivery) == audio_digest(BASE)
    assert delivery.stat().st_size < 50*1024**2
    run("ffmpeg", "-v", "error", "-i", delivery, "-map", "0:v:0", "-map", "0:a:0", "-f", "null", "-")
    with delivery.open("rb") as cut:
        sha = hashlib.file_digest(cut, "sha256").hexdigest()
    return {"sha256": sha, "frames": TOTAL, "duration": TOTAL/FPS, "bytes": delivery.stat().st_size,
            "identical_decoded_audio_to_v229": True, "shots_with_added_story_motion": sum(s["mode"] != "keep" for s in shots),
            "story_shots_preserved": sum(s["mode"] == "keep" for s in shots),
            "art_mattes": [{"start":a/FPS,"end":b/FPS,"zone":name,"bounds":bounds} for a,b,name,bounds,_,_ in LEARNING]}


def build_story():
    source = lowres()
    keys, shots = design_story(source[REPLAY:REPLAY+STORY])
    (HERE / "story-camera-cues.json").write_text(json.dumps(shots, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    encode_frames(MASTER, story_frames(keys))
    author_project()
    for flags in (["--lint-only"], ["--workers","1"]):
        subprocess.run(["python", "-m", "vidkit", "video-build", str(PROJECT), *flags], cwd=ROOT/"tools/vidkit", check=True)



def finish():
    shots = json.loads((HERE / "story-camera-cues.json").read_text(encoding="utf-8"))
    pending = OUT.with_suffix(".pending.mp4")
    encode_frames(pending, release_frames(PROJECT/"build/pilot01-story-comic-v230.mkv"), rate="400k", audio_base=True)
    evidence = verify(pending, shots)
    pending.replace(OUT)
    (HERE / "full-cut-measurements.json").write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(evidence)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assemble-only", action="store_true", help="reuse the checked story picture and native Comic render")
    options = parser.parse_args()
    cv2.setNumThreads(2)
    if not options.assemble_only:
        build_story()
    finish()
