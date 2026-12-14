"""Rebuild the Pilot 01 review cut from a local v2.37 and a cleared VP-032 mix."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

import numpy as np
from scipy.signal import correlate


RATE = 48_000
FPS = 30
DURATION = 775.5
SUMMARY_INSERT = 743
HOLD = 8
ORI_START = 721.4
KITCHEN_ORIGINS = (2_324_104, 26_066_320)
GALLERY_STARTS = (6_438_216, 30_180_432)


def probe(path, *args):
    return json.loads(subprocess.check_output(["ffprobe", "-v", "error", *args, "-of", "json", str(path)]))


def audio(path, filters=None):
    af = ["-af", filters] if filters else []
    raw = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", str(path), "-map", "0:a:0", *af, "-ac", "2", "-ar", str(RATE), "-f", "f32le", "-"]
    )
    return np.frombuffer(raw, np.float32).reshape(-1, 2)


def sample(seconds):
    return round(seconds * RATE)


def match_offset(mix, reference, expected):
    mono = reference.mean(axis=1)
    radius = sample(0.15)
    search = mix[expected-radius:expected+len(reference)+radius].mean(axis=1)
    matches = correlate(search, mono, mode="valid", method="fft")
    index = int(np.argmax(matches))
    length = len(mono)
    score = matches[index] / (np.linalg.norm(mono) * np.linalg.norm(search[index:index+length]))
    return expected - radius + index, float(score)


def replace(mix, first, new, fade, *, outside=False):
    end = first + len(new)
    ramp = np.linspace(0, 1, fade, dtype=np.float32)[:, None]
    if outside:
        mix[first-fade:first] *= 1-ramp
        mix[end:end+fade] *= ramp
        new[:fade] *= ramp
        new[-fade:] *= 1-ramp
    else:
        new[:fade] = mix[first:first+fade] * (1-ramp) + new[:fade] * ramp
        new[-fade:] = mix[end-fade:end] * ramp + new[-fade:] * (1-ramp)
    mix[first:end] = new


def process_audio(args, mix):
    assets = args.pilot / "assets/audio"
    music = audio(assets / "music/BGM-01_urban-acoustic-warm_30s.mp3")
    street = audio(assets / "sfx/dynamic-editing/VA-321_s05-street-bed-bed.mp3")
    old = audio(args.original_mix)
    new = audio(args.clean_mix)
    start = sample(8)
    end = sample(26.15)
    evidence = []
    laugh = audio(
        assets / "lines/T25_gemma_end_laugh.mp3",
        "atrim=start=0.09:end=0.66,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
        "highpass=f=90,volume=4dB,afade=t=in:d=0.025,afade=t=out:st=0.49:d=0.08",
    )
    # Anchor on the spoken reaction, outside the inserted laugh.
    anchor = sample(22)
    for origin, laugh_at in zip(KITCHEN_ORIGINS, (64.43, 559.03), strict=True):
        located, score = match_offset(mix, old[anchor:anchor+sample(.5)], origin + anchor)
        assert score > .98, (origin, score)
        origin = located - anchor
        patch = new[start:end].copy()
        # Match the existing voice gain on a stable section near the end of the cue.
        foreground = old[anchor:anchor+sample(.5)]
        adjacent = mix[located:located+len(foreground)]
        gain = float(np.sum(adjacent * foreground) / np.sum(foreground * foreground))
        assert .75 <= gain <= 1.24, gain
        patch *= gain
        first = origin + start
        offset = sample(laugh_at) - first
        patch[offset:offset+len(laugh)] += laugh
        replace(mix, first, patch, sample(.08))
        evidence.append({"cue": "S04 clean VP-032 and Jessica laugh", "samples": [first, first+len(patch)], "anchor_correlation": score, "voice_gain": gain})

    gallery = audio(args.pilot / "owner-review/pacing-pass/environment-v2.15/ENV06-B-v215-travel-grid-gallery.mp4")
    start = sample(1.93)
    length = sample(2.7)
    for expected in GALLERY_STARTS:
        located, score = match_offset(mix, gallery[start:start+sample(.8)], expected)
        assert score > .95, (expected, score)
        # Keep the two clean stems at the approximate level of the existing bed.
        old_gallery_rms = np.sqrt(np.mean(mix[located:located+length] ** 2))
        clean_gallery = music[sample(9):sample(9)+length] * .18 + street[sample(1):sample(1)+length] * .28
        gain = float(np.clip(old_gallery_rms / np.sqrt(np.mean(clean_gallery ** 2)), .5, 1.5))
        replace(mix, located, clean_gallery * gain, sample(.06), outside=True)
        evidence.append({"cue": "ENV06-B clean BGM and street bed", "samples": [located,located+length], "anchor_correlation": score, "bed_gain": gain})

    take = audio(args.pilot / "owner-review/qg7-audio-revision/ORI-06_jessica_candidate.mp3", "highpass=f=75,volume=-1dB")
    first = sample(ORI_START)
    mix[first:first+len(take)] = mix[first:first+len(take)] * .4 + take
    evidence.append({"cue": "ORI-06 Jessica", "samples": [first, first+len(take)]})
    insert = sample(SUMMARY_INSERT)
    return np.concatenate((mix[:insert], np.zeros((sample(HOLD), 2), np.float32), mix[insert:])), evidence


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ("pilot", "base", "original_mix", "clean_mix", "output"):
        cli.add_argument(name, type=Path)
    args = cli.parse_args()
    mix, evidence = process_audio(args, audio(args.base)[:sample(DURATION)].copy())
    assert np.max(np.abs(mix)) < 1
    output = args.output
    raw = output.with_suffix(".f32")
    mix.tofile(raw)
    source_chapters = probe(args.base, "-show_chapters")["chapters"]
    metadata = output.with_suffix(".ffmetadata")
    blocks = [";FFMETADATA1", "title=Weekend Plans - review v2.39"]
    for chapter in source_chapters:
        start, end = (float(chapter[key]) for key in ("start_time", "end_time"))
        blocks += ["[CHAPTER]", "TIMEBASE=1/1000",
                   f"START={round(1000 * (start + (HOLD if start > SUMMARY_INSERT else 0)))}",
                   f"END={round(1000 * (end + (HOLD if end > SUMMARY_INSERT else 0)))}",
                   "title=" + chapter["tags"]["title"]]
    metadata.write_text("\n".join(blocks) + "\n", encoding="utf-8")
    frame = SUMMARY_INSERT * FPS
    # Clone the last frame of the readable summary, then resume the original cut
    # at the very next frame. The original cafe bridge and outro stay in sync.
    graph = (
        f"[0:v]split=2[a][b];[a]trim=end_frame={frame},setpts=PTS-STARTPTS,"
        f"tpad=stop_mode=clone:stop={HOLD * FPS}[before];"
        f"[b]trim=start_frame={frame},setpts=PTS-STARTPTS[after];"
        "[before][after]concat=n=2:v=1:a=0[v]"
    )
    pending = output.with_suffix(".pending.mp4")
    subprocess.run([
        "ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(args.base),
        "-f", "f32le", "-ar", str(RATE), "-ac", "2", "-i", str(raw), "-i", str(metadata),
        "-filter_complex", graph, "-map", "[v]", "-map", "1:a:0", "-map_metadata", "2", "-map_chapters", "2",
        "-c:v", "h264_nvenc", "-preset", "p5", "-cq", "18", "-b:v", "0", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(pending)
    ], check=True)
    subprocess.run(["ffmpeg", "-nostdin", "-xerror", "-v", "error", "-i", str(pending),
                    "-map", "0:v:0", "-map", "0:a:0", "-f", "null", "-"], check=True)
    video = probe(pending, "-select_streams", "v:0", "-show_streams")["streams"][0]
    assert int(video["nb_frames"]) == round((DURATION+HOLD)*FPS)
    assert (video["width"], video["height"], video["avg_frame_rate"]) == (1920, 1080, "30/1")
    pending.replace(output)
    with output.open("rb") as handle:
        digest = hashlib.file_digest(handle, "sha256").hexdigest()
    report = {"sha256": digest, "frames": int(video["nb_frames"]), "seconds": float(video["duration"]),
              "decoded": True, "pcm_peak": float(np.max(np.abs(mix))), "patches": evidence,
              "chapters": probe(output, "-show_chapters")["chapters"]}
    output.with_suffix(".json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    raw.unlink()
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
