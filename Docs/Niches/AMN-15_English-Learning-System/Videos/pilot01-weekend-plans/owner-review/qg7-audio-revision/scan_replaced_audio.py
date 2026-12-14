"""Scan the complete mix for repeatable alignments with the two replaced sources."""
import argparse
from pathlib import Path
import json
import subprocess

import numpy as np
from scipy.signal import correlate, find_peaks


RATE = 4000


def decode(path):
    raw = subprocess.check_output([
        "ffmpeg", "-nostdin", "-v", "error", "-i", str(path), "-map", "0:a:0",
        "-af", "highpass=f=90,lowpass=f=1700", "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"
    ])
    return np.frombuffer(raw, dtype=np.float32)


def scan(mix, ref, offsets, duration, minimum):
    length = round(duration * RATE)
    energies = np.r_[0, np.cumsum(mix.astype(np.float64)**2)]
    powers = np.sqrt(np.maximum(energies[length:] - energies[:-length], 1e-8))
    hits = []
    for offset in offsets:
        window = ref[round(offset*RATE):round(offset*RATE)+length]
        score = np.abs(correlate(mix, window, mode="valid", method="fft")) / (np.linalg.norm(window) * powers)
        indices, _ = find_peaks(score, height=minimum, distance=round(RATE*.1))
        hits += [(float(i/RATE-offset), offset, float(score[i])) for i in indices]
    aligned = []
    for origin, _, _ in sorted(hits, key=lambda hit: -hit[2]):
        if any(abs(existing["origin_seconds"]-origin) < .020 for existing in aligned):
            continue
        group = {}
        for found, offset, score in hits:
            if abs(found-origin) < .012:
                group[offset] = max(group.get(offset, 0), score)
        if len(group) >= 3:
            aligned.append({"origin_seconds":round(origin,4), "windows":{str(k):round(v,4) for k,v in sorted(group.items())}})
    return sorted(aligned,key=lambda entry:entry["origin_seconds"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for path in ("pilot", "baseline", "review", "evidence"):
        parser.add_argument(path,type=Path)
    args = parser.parse_args()
    refs = {
        "VA-763": (args.pilot/"assets/audio/music/VA-763_Kitchen_To_Sofa.mp3",
                   (1, 2.3, 4, 5.7, 7, 8.3, 10, 12, 13.5, 15), .8, .47),
        "ENV06-B premix": (args.pilot/"owner-review/pacing-pass/environment-v2.15/ENV06-B-v215-travel-grid-gallery.mp4",
                            (2, 2.5, 3, 3.5, 4), .55, .68),
    }
    baseline, review = decode(args.baseline), decode(args.review)
    report={}
    for name,(source,offsets,duration,threshold) in refs.items():
        ref=decode(source)
        report[name]={"reference_offsets":offsets, "window_seconds":duration, "minimum_correlation":threshold,
                      "baseline":scan(baseline,ref,offsets,duration,threshold),
                      "review":scan(review,ref,offsets,duration,threshold)}
    args.evidence.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2))


if __name__=="__main__":
    main()
