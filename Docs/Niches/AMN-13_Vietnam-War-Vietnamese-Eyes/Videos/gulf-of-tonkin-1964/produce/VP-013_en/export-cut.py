"""Build VP-013 and add its opening flotilla and closing CTA."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quality", choices=("sample", "final"), default="final")
    parser.add_argument("--compose-only", action="store_true",
                        help="Apply overlays to the base cut already built from these inputs.")
    options = parser.parse_args()

    project = Path(__file__).resolve().parent
    repo = next(parent for parent in project.parents if (parent / "vidkit.cmd").is_file())
    base = project / "build" / "gulf-of-tonkin-1964.mp4"
    output = base.with_name("gulf-of-tonkin-1964_CTA-hoan-chinh.mp4")
    pending = output.with_suffix(".pending.mp4")
    if not options.compose_only:
        manifest = project / "build-manifest.json"
        previous_stamp = manifest.stat().st_mtime_ns if manifest.exists() else None
        temporary_dir = base.parent / "render-temp"
        map_cache = temporary_dir / "vidkit_natural_earth"
        map_cache.mkdir(parents=True, exist_ok=True)
        for dataset in (repo / "tools" / "vidkit" / "cache" / "natural_earth").glob("*.geojson"):
            shutil.copy2(dataset, map_cache / dataset.name)
        render_env = dict(os.environ, TEMP=str(temporary_dir), TMP=str(temporary_dir))
        build = subprocess.run([sys.executable, "-m", "vidkit", "video-make", str(project),
                                "--quality", options.quality, "--accel", "fast"], cwd=repo / "tools" / "vidkit",
                               env=render_env)
        if build.returncode:
            if not (base.is_file() and manifest.is_file()) or manifest.stat().st_mtime_ns == previous_stamp:
                build.check_returncode()
            report = json.loads(manifest.read_text(encoding="utf-8"))
            with base.open("rb") as source:
                digest = hashlib.file_digest(source, "sha256").hexdigest()[:12]
            if report["output"]["sha256_12"] != digest or not report["checks"]["flag"]:
                build.check_returncode()
            print(f"Vidkit review flags for this build: {', '.join(report['checks']['flag'])}.", file=sys.stderr)

    duration = float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(base)], text=True))
    if abs(duration - 550.567) > 0.1:
        raise SystemExit(f"Base lasts {duration:.3f} s. Recheck overlay timing against the new cut.")

    font = (Path(os.environ["SystemRoot"]) / "Fonts" / "arialbd.ttf").as_posix().replace(":", r"\:")
    copy = (
        ("WHERE THEY STOOD", 176, 34, "0xd6a84e"),
        ("The Vietnam War,", 280, 55, "0xf2efe6"),
        ("told from where they stood.", 350, 55, "0xf2efe6"),
        ("Subscribe for more stories.", 452, 35, "0xf2efe6"),
    )
    cta = [
        f"drawtext=fontfile='{font}':text='{line}':x=110:y={y}:fontsize={size}:fontcolor={colour}:"
        "borderw=3:bordercolor=0x0c0e12:alpha='clip((t-547.3)/0.7,0,1)'"
        for line, y, size, colour in copy
    ]
    filters = ",".join(["ass=opening-flotilla.ass", "tpad=stop_mode=clone:stop_duration=4.5", *cta])
    preset, cq = ("p5", "18") if options.quality == "final" else ("p4", "21")
    subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(base),
        "-vf", filters, "-af", "apad=pad_dur=4.5", "-c:v", "h264_nvenc",
        "-preset", preset, "-rc", "vbr", "-cq", cq, "-b:v", "0",
        "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
        "-color_trc", "bt709", "-bsf:v", "h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1",
        "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart",
        "-shortest", str(pending),
    ], cwd=project, check=True)
    pending.replace(output)
    print(output)


if __name__ == "__main__":
    main()
