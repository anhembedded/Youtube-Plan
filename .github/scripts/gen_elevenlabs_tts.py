#!/usr/bin/env python3
"""Shared ElevenLabs REST API TTS generator with Request Stitching (all niches).

Supports both 05b_VOICE_PRODUCTION.md layouts:
  - SINGLE_STREAM (§4 ```text blocks, e.g. AMN-16)
  - DUAL (§4b ```tsv + §3b filenames/beats, e.g. AMN-13)

Safety defaults:
  - --dry-run is ON by default (never calls the API or spends credits).
  - Pass --execute explicitly (with ELEVENLABS_API_KEY in env) to generate audio.
  - Refuses BANNED_TAGS, SSML <break>, baked [pause]/[nghỉ], and inline IPA
    "/.../" when --lang vi (failed 2026-12-22 ear check on eleven_v4 VI).
  - Never prints or logs ELEVENLABS_API_KEY.
  - Skips existing output files unless --force or --ids is paired with --force.

Outputs (when --execute):
  - Audio files at exact relative paths declared in 05b under --out-dir parent.
  - manifest.json (request_id, has_prev, has_next, voice_id, chars, text).
  - durations.json (measured via ffprobe if available).

Usage:
    python .github/scripts/gen_elevenlabs_tts.py <05b.md> --out-dir <voice_dir> --voice-id <id>
    python .github/scripts/gen_elevenlabs_tts.py <05b.md> --out-dir <voice_dir> --voice-map voices.json
    python .github/scripts/gen_elevenlabs_tts.py <05b.md> --out-dir <voice_dir> --voice-id <id> --ids T001,T002 --execute
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from strip_voice_tags import BANNED_TAGS, strip_all_tags  # noqa: E402
from voice_line_ids import VOICE_LINE_ID  # noqa: E402

API_BASE = "https://api.elevenlabs.io/v1/text-to-speech"
VIBI_API_BASE = "https://api.vibi.pro"
TAG_RE = re.compile(r"\[([^\[\]\n]+)\]")
SSML_OR_PAUSE_RE = re.compile(r"<\s*break\b|\[(?:pause|long\s+pause|short\s+pause|nghỉ)[^\]]*\]", re.IGNORECASE)
INLINE_IPA_RE = re.compile(r'"/[^"\n]+/"')

FULL_LINE_ID = r"T\d+(?:\.\d+)*[a-z]?"
SEC_HEAD_RE = re.compile(r"^###\s+(?:Beat\s+)?`?((?:SC|B)-?\d+(?:\.\d+)?)`?(?:[^\n]*)$", re.MULTILINE | re.IGNORECASE)
SEC4_LINE_RE = re.compile(
    rf"^\*\*`({FULL_LINE_ID})`\*\*(?:\s*\(`([^`]+)`[^)]*\))?[^\n]*?->\s*`([^`]+)`[^\n]*\n```text\s*\n(.*?)\n```",
    re.MULTILINE | re.DOTALL,
)
SEC3B_ROW_RE = re.compile(
    rf"^\|\s*`({FULL_LINE_ID})`\s*\|\s*`?((?:SC|B)-?\d+(?:\.\d+)?)`?\s*\|\s*([^|]+?)\s*\|[^|]*\|\s*`([^`]+)`\s*\|",
    re.MULTILINE | re.IGNORECASE,
)
TSV_BLOCK_RE = re.compile(r"```tsv\s*\n(.*?)\n```", re.DOTALL)


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s)).strip()


def _extract_section(text: str, heading_pat: str) -> str:
    m = re.search(heading_pat, text, re.MULTILINE)
    if not m:
        return ""
    rest = text[m.end():]
    nxt = re.search(r"^##\s+\d+", rest, re.MULTILINE)
    return rest[:nxt.start()] if nxt else rest


def _unit_key(label: str) -> str:
    m = re.match(r"^(SC|B)-?(\d+)$", label.strip(), re.IGNORECASE)
    return f"{m.group(1).upper()}-{int(m.group(2)):02d}" if m else label.strip().upper()


def parse_05b_items(path_05b: str) -> tuple[str, list[dict]]:
    text = Path(path_05b).read_text(encoding="utf-8")
    sec3b = _extract_section(text, r"^##\s+3b\.")
    sec4 = _extract_section(text, r"^##\s+4\.")
    sec4b = _extract_section(text, r"^##\s+4b\.")

    items: list[dict] = []
    if sec4b.strip():
        layout = "DUAL"
        meta: dict[str, tuple[str, str, str]] = {}
        for m in SEC3B_ROW_RE.finditer(sec3b):
            meta[m.group(1)] = (_unit_key(m.group(2)), _norm(m.group(3)).upper(), m.group(4).strip())
        for blk in TSV_BLOCK_RE.findall(sec4b):
            for raw in blk.splitlines():
                ln = raw.strip()
                if not ln or ln.lower().startswith("id\t") or "\t" not in ln:
                    continue
                tid, payload = ln.split("\t", 1)
                tid = tid.strip()
                if not re.fullmatch(VOICE_LINE_ID, tid):
                    continue
                unit, speaker, fname = meta.get(tid, ("ALL", "NARRATOR", f"{tid}.mp3"))
                items.append({
                    "tid": tid,
                    "unit": unit,
                    "speaker": speaker,
                    "file": fname,
                    "payload": _norm(payload),
                })
    else:
        layout = "SINGLE_STREAM"
        heads = list(SEC_HEAD_RE.finditer(sec4))
        if heads:
            for i, hm in enumerate(heads):
                end = heads[i + 1].start() if i + 1 < len(heads) else len(sec4)
                unit = _unit_key(hm.group(1))
                for m in SEC4_LINE_RE.finditer(sec4[hm.end():end]):
                    speaker = _norm(m.group(2)).upper() if m.group(2) else "NARRATOR"
                    items.append({
                        "tid": m.group(1),
                        "unit": unit,
                        "speaker": speaker,
                        "file": m.group(3).strip(),
                        "payload": _norm(m.group(4)),
                    })
        else:
            for m in SEC4_LINE_RE.finditer(sec4):
                speaker = _norm(m.group(2)).upper() if m.group(2) else "NARRATOR"
                items.append({
                    "tid": m.group(1),
                    "unit": "ALL",
                    "speaker": speaker,
                    "file": m.group(3).strip(),
                    "payload": _norm(m.group(4)),
                })

    return layout, items


def validate_items(items: list[dict], lang: str) -> list[str]:
    errs: list[str] = []
    banned_lc = {b.lower() for b in BANNED_TAGS}
    for it in items:
        p = it["payload"]
        if SSML_OR_PAUSE_RE.search(p):
            errs.append(f"{it['tid']}: forbidden SSML <break> or baked pause tag")
        for t in TAG_RE.findall(p):
            if t.strip().lower() in banned_lc:
                errs.append(f"{it['tid']}: BANNED_TAG [{t.strip()}]")
        if lang.lower() == "vi" and INLINE_IPA_RE.search(p):
            errs.append(f"{it['tid']}: inline IPA \"/.../\" is blocked for Vietnamese eleven_v4 (2026-12-22)")
    return errs


def build_stitch_context(items: list[dict], scope: str = "speaker") -> list[dict]:
    """Attach clean previous_text / next_text within the same unit (and speaker if scope=speaker)."""
    enriched: list[dict] = []
    n = len(items)
    for i, it in enumerate(items):
        prev_txt = ""
        next_txt = ""
        for j in range(i - 1, -1, -1):
            if items[j]["unit"] != it["unit"]:
                break
            if scope == "speaker" and items[j]["speaker"] != it["speaker"]:
                continue
            prev_txt, _ = strip_all_tags(items[j]["payload"])
            break
        for j in range(i + 1, n):
            if items[j]["unit"] != it["unit"]:
                break
            if scope == "speaker" and items[j]["speaker"] != it["speaker"]:
                continue
            next_txt, _ = strip_all_tags(items[j]["payload"])
            break
        copy = dict(it)
        copy["previous_text"] = prev_txt.strip()
        copy["next_text"] = next_txt.strip()
        enriched.append(copy)
    return enriched


def probe_duration(path: Path) -> float | None:
    try:
        out = subprocess.check_output(
            [
                "ffprobe", "-v", "error",
                "-show_entries", "format=duration",
                "-of", "default=noprint_wrappers=1:nokey=1",
                str(path),
            ],
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        return round(float(out), 3)
    except Exception:
        return None


def resolve_voice_id(speaker: str, default_voice_id: str | None, voice_map: dict[str, str]) -> str | None:
    if speaker in voice_map:
        return voice_map[speaker]
    if default_voice_id:
        return default_voice_id
    return None


def call_elevenlabs_tts(
    *,
    api_key: str,
    voice_id: str,
    model_id: str,
    output_format: str,
    text: str,
    lang: str,
    stability: float,
    similarity_boost: float,
    previous_text: str,
    next_text: str,
    previous_request_ids: list[str],
) -> tuple[bytes, str]:
    url = f"{API_BASE}/{voice_id}?output_format={output_format}"
    body: dict = {
        "text": text,
        "model_id": model_id,
        "language_code": lang,
        "voice_settings": {
            "stability": stability,
            "similarity_boost": similarity_boost,
        },
    }
    if previous_text:
        body["previous_text"] = previous_text
    if next_text:
        body["next_text"] = next_text
    if previous_request_ids:
        body["previous_request_ids"] = previous_request_ids[-3:]

    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        headers={
            "xi-api-key": api_key,
            "Content-Type": "application/json",
            "Accept": "audio/mpeg",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            audio = resp.read()
            req_id = resp.headers.get("request-id", "")
            return audio, req_id
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:300]
        raise RuntimeError(f"HTTP {exc.code}: {detail}") from exc


def load_api_key(env_name: str) -> str:
    val = os.environ.get(env_name, "").strip()
    if val:
        return val
    env_path = Path(".env")
    if env_path.exists():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if s.startswith(f"{env_name}="):
                return s.split("=", 1)[1].strip().strip('"').strip("'")
    return ""


def convert_to_wav_if_needed(audio_bytes: bytes, dest: Path) -> int:
    if dest.suffix.lower() != ".wav" or audio_bytes[:4] == b"RIFF":
        dest.write_bytes(audio_bytes)
        return len(audio_bytes)
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tf:
        tf.write(audio_bytes)
        tmp_mp3 = Path(tf.name)
    try:
        subprocess.run(
            [
                "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                "-i", str(tmp_mp3),
                "-ar", "44100", "-ac", "1", "-c:a", "pcm_s16le",
                str(dest),
            ],
            check=True,
        )
        return dest.stat().st_size
    finally:
        tmp_mp3.unlink(missing_ok=True)


def call_vibi_tts(
    *,
    api_key: str,
    voice_id: str,
    model_id: str,
    text: str,
    lang: str,
    stability: float,
    similarity_boost: float,
    poll_interval_s: float = 2.0,
    timeout_s: float = 180.0,
) -> tuple[bytes, str]:
    url = f"{VIBI_API_BASE}/v1/text-to-speech/{voice_id}"
    body = {
        "text": text,
        "model_id": model_id,
        "provider": "elevenlabs",
        "language_code": lang,
        "voice_settings": {
            "stability": stability,
            "similarity_boost": similarity_boost,
        },
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        headers={
            "xi-api-key": api_key,
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "Mozilla/5.0",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            created = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:300]
        raise RuntimeError(f"VIBI HTTP {exc.code}: {detail}") from exc

    task_id = str(created.get("id", "")).strip()
    if not task_id:
        raise RuntimeError(f"VIBI missing task id: {created}")

    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        time.sleep(poll_interval_s)
        poll_req = urllib.request.Request(
            f"{VIBI_API_BASE}/v1/history/{task_id}",
            headers={"xi-api-key": api_key, "Accept": "application/json", "User-Agent": "Mozilla/5.0"},
            method="GET",
        )
        with urllib.request.urlopen(poll_req, timeout=30) as resp:
            st = json.loads(resp.read().decode("utf-8"))
        status = str(st.get("status", "")).lower()
        if status == "completed":
            res = st.get("result") or {}
            audio_url = res.get("audio_url") or st.get("audio_url")
            if not audio_url:
                raise RuntimeError(f"VIBI task {task_id} completed without audio_url: {st}")
            dl_req = urllib.request.Request(audio_url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(dl_req, timeout=60) as aresp:
                return aresp.read(), task_id
        if status == "failed":
            raise RuntimeError(f"VIBI task {task_id} failed: {st}")

    raise RuntimeError(f"VIBI task {task_id} timed out after {timeout_s}s")


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate per-line ElevenLabs TTS with Request Stitching (dry-run default).")
    ap.add_argument("file_05b", help="Path to 05b_VOICE_PRODUCTION.md")
    ap.add_argument("--out-dir", required=True, help="Output folder for generated audio files + manifest/durations")
    ap.add_argument("--provider", choices=("elevenlabs", "vibi"), default="elevenlabs", help="TTS provider branch (default: elevenlabs)")
    ap.add_argument("--voice-id", help="Default ElevenLabs voice_id (for single-voice K1)")
    ap.add_argument("--voice-map", help="Optional JSON file mapping UPPERCASE speaker -> voice_id (for multi-voice K2)")
    ap.add_argument("--lang", default="vi", help="ISO language code (default: vi)")
    ap.add_argument("--model", default="eleven_v4", help="ElevenLabs model_id (default: eleven_v4)")
    ap.add_argument("--output-format", default="mp3_44100_192", help="API output format (default: mp3_44100_192)")
    ap.add_argument("--stability", type=float, default=0.42, help="Default voice_settings.stability (default: 0.42; overridden by --stability-map)")
    ap.add_argument("--stability-map", help="Optional JSON file mapping T-ID or scene/unit key (e.g. 'SC-07') -> stability float [0.0, 1.0]")
    ap.add_argument("--similarity-boost", type=float, default=0.78, help="voice_settings.similarity_boost (default: 0.78)")
    ap.add_argument("--stitch-scope", choices=("speaker", "unit"), default="speaker", help="Context stitching scope")
    ap.add_argument("--ids", help="Comma-separated subset of T-IDs (e.g. T001,T002)")
    ap.add_argument("--force", action="store_true", help="Overwrite existing audio files")
    ap.add_argument("--execute", action="store_true", help="Actually call ElevenLabs API (spends credits). Omit for dry-run.")
    args = ap.parse_args()

    layout, all_items = parse_05b_items(args.file_05b)
    if not all_items:
        print("ERROR: No T-ID blocks parsed from 05b.", file=sys.stderr)
        return 1

    enriched = build_stitch_context(all_items, scope=args.stitch_scope)
    selected_ids = {x.strip() for x in args.ids.split(",") if x.strip()} if args.ids else None
    targets = [it for it in enriched if (selected_ids is None or it["tid"] in selected_ids)]

    errs = validate_items(targets, args.lang)
    if errs:
        print("VALIDATION FAILED:", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 1

    voice_map: dict[str, str] = {}
    if args.voice_map:
        raw_map = json.loads(Path(args.voice_map).read_text(encoding="utf-8"))
        voice_map = {_norm(k).upper(): str(v).strip() for k, v in raw_map.items()}

    out_dir = Path(args.out_dir)
    missing_voices = sorted({
        it["speaker"]
        for it in targets
        if not resolve_voice_id(it["speaker"], args.voice_id, voice_map)
    })
    total_chars = sum(len(it["payload"]) for it in targets)
    with_prev = sum(1 for it in targets if it["previous_text"])
    with_next = sum(1 for it in targets if it["next_text"])

    print(
        f"PLAN: provider={args.provider}, layout={layout}, model={args.model}, lang={args.lang}, format={args.output_format}, "
        f"stitch={args.stitch_scope}, selected={len(targets)}/{len(all_items)}, "
        f"chars={total_chars}, has_prev={with_prev}, has_next={with_next}",
        flush=True,
    )
    if missing_voices:
        print(f"WARNING: Missing voice_id for speaker(s): {missing_voices}")

    if not args.execute:
        for it in targets[:5]:
            print(
                f"  DRY  {it['tid']} ({it['unit']}, {it['speaker']}) -> {Path(it['file']).name} "
                f"| prev={bool(it['previous_text'])} next={bool(it['next_text'])} | {len(it['payload'])} chars"
            )
        if len(targets) > 5:
            print(f"  ... ({len(targets) - 5} more item(s))")
        print("DRY-RUN: No API calls made and no credits spent. Pass --execute to generate.")
        return 0

    env_name = "VIBI_API_KEY" if args.provider == "vibi" else "ELEVENLABS_API_KEY"
    api_key = load_api_key(env_name)
    if not api_key:
        print(f"ERROR: {env_name} is not set in environment or .env.", file=sys.stderr)
        return 1
    if missing_voices:
        print("ERROR: Cannot execute with missing voice_id(s).", file=sys.stderr)
        return 1

    out_dir.mkdir(parents=True, exist_ok=True)
    manifest_clips: list[dict] = []
    durations: dict[str, float] = {}
    beat_totals: dict[str, float] = {}
    req_history: dict[tuple[str, str], list[str]] = {}

    stability_map: dict[str, float] = {}
    if args.stability_map:
        raw_smap = json.loads(Path(args.stability_map).read_text(encoding="utf-8"))
        for k, v in raw_smap.items():
            fv = float(v)
            if not (0.0 <= fv <= 1.0):
                raise SystemExit(f"Invalid stability value for {k!r}: {v} (must be in [0.0, 1.0])")
            stability_map[str(k).strip().upper()] = fv

    def _line_stability(item: dict) -> float:
        tid_k = item["tid"].strip().upper()
        unit_k = item["unit"].strip().upper()
        if tid_k in stability_map:
            return stability_map[tid_k]
        if unit_k in stability_map:
            return stability_map[unit_k]
        return args.stability

    for it in targets:
        dest = out_dir / Path(it["file"]).name
        vid = resolve_voice_id(it["speaker"], args.voice_id, voice_map)
        assert vid is not None
        line_stab = _line_stability(it)
        if dest.exists() and not args.force:
            print(f"SKIP {it['tid']} -> {dest.name} (exists; pass --force to overwrite)", flush=True)
            dur = probe_duration(dest)
            if dur is not None:
                durations[it["tid"]] = dur
                beat_totals[it["unit"]] = round(beat_totals.get(it["unit"], 0.0) + dur, 3)
            continue

        hist_key = (it["unit"], it["speaker"] if args.stitch_scope == "speaker" else "*")
        prev_ids = req_history.get(hist_key, [])
        if args.provider == "vibi":
            audio, req_id = call_vibi_tts(
                api_key=api_key,
                voice_id=vid,
                model_id=args.model,
                text=it["payload"],
                lang=args.lang,
                stability=line_stab,
                similarity_boost=args.similarity_boost,
            )
        else:
            audio, req_id = call_elevenlabs_tts(
                api_key=api_key,
                voice_id=vid,
                model_id=args.model,
                output_format=args.output_format,
                text=it["payload"],
                lang=args.lang,
                stability=line_stab,
                similarity_boost=args.similarity_boost,
                previous_text=it["previous_text"],
                next_text=it["next_text"],
                previous_request_ids=prev_ids,
            )
        written_bytes = convert_to_wav_if_needed(audio, dest)
        if req_id and args.provider == "elevenlabs":
            req_history.setdefault(hist_key, []).append(req_id)

        dur = probe_duration(dest)
        if dur is not None:
            durations[it["tid"]] = dur
            beat_totals[it["unit"]] = round(beat_totals.get(it["unit"], 0.0) + dur, 3)

        manifest_clips.append({
            "tid": it["tid"],
            "unit": it["unit"],
            "speaker": it["speaker"],
            "voice_id": vid,
            "stability": line_stab,
            "file": dest.name,
            "bytes": written_bytes,
            "chars": len(it["payload"]),
            "duration_s": dur,
            "request_id": req_id,
            "has_prev": bool(it["previous_text"]),
            "has_next": bool(it["next_text"]),
            "text": it["payload"],
        })
        print(f"DONE {it['tid']} -> {dest.name} ({written_bytes} B, {dur} s, req={req_id})", flush=True)

    (out_dir / "manifest.json").write_text(
        json.dumps(
            {
                "model_id": args.model,
                "language_code": args.lang,
                "output_format": args.output_format,
                "stitch_scope": args.stitch_scope,
                "total_chars": sum(c["chars"] for c in manifest_clips),
                "clips": manifest_clips,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    total_s = round(sum(durations.values()), 3)
    mm, ss = divmod(total_s, 60)
    (out_dir / "durations.json").write_text(
        json.dumps(
            {
                "model_id": args.model,
                "output_format": args.output_format,
                "total_clips_expected": len(targets),
                "total_clips_measured": len(durations),
                "total_vo_seconds": total_s,
                "total_vo_mmss": f"{int(mm):02d}:{ss:05.2f}",
                "beat_totals_s": beat_totals,
                "clips_s": durations,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"SAVED manifest.json and durations.json in {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
