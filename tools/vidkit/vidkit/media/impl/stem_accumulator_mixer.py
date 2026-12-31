"""Chunked NumPy stem accumulator mixer with single FFmpeg final pass (EPIC-059C)."""
from __future__ import annotations

import concurrent.futures
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from collections.abc import Callable, Sequence
from pathlib import Path

from vidkit.core import Loudness, Reporter, SoundCue, SoundMixer

from ..contracts.cue_decoder import CueDecoder
from ..models.errors import MediaError, ToolNotFound
from .cue_decoder import StandardCueDecoder
from .ffmpeg_args import ffmpeg_base_args
from .ffmpeg_progress import run_ffmpeg_with_progress
from .ffmpeg_sound_mixer import FfmpegSoundMixer

__all__ = ["MIXER_VERSION", "StemAccumulatorMixer"]

MIXER_VERSION = "stem-v2"
POCKET_EQ_BGM = "equalizer=f=2200:t=q:w=1.2:g=-3.0"
POCKET_EQ_SFX = "equalizer=f=2400:t=q:w=1.4:g=-1.5"
ProgressCallback = Callable[[float, float, str], None]


def _cue_sort_key(cue: SoundCue) -> tuple:
    return (cue.start, cue.path.as_posix(), cue.kind, cue.seconds or -1.0, cue.gain_db)


def _stem_cache_key(cues: Sequence[SoundCue], seconds: float, rate: int) -> str:
    entries = []
    for c in sorted(cues, key=_cue_sort_key):
        try:
            st = c.path.stat()
            meta = [st.st_size, st.st_mtime_ns]
        except OSError:
            meta = [None, None]
        entries.append([c.path.as_posix(), meta, c.start, c.seconds,
                        list(c.clip) if c.clip else None, c.speed, c.gain_db,
                        c.loop, c.fade_in, c.fade_out, c.kind])
    raw = json.dumps({"v": MIXER_VERSION, "r": rate, "s": round(seconds, 6), "c": entries},
                     sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


class StemAccumulatorMixer(SoundMixer):
    """Sums cues into 3 headerless raw ``.f32`` stems in fixed 30 s chunks, then runs one FFmpeg final pass.

    When ``pocket_eq=True`` and a ``voice`` stem is present (including during ``mix_ducked_background()``),
    gentle vocal-pocket EQ notches are carved on ``bgm`` and ``other``. When ``export_stems_dir`` is set,
    pre-loudnorm ``D_dialogue.wav``, ``M_music_ducked.wav``, and ``E_effects.wav`` stems are written alongside
    the mix.

    >>> StemAccumulatorMixer.__name__
    'StemAccumulatorMixer'
    """

    def __init__(self, ffmpeg: str = "ffmpeg", rate: int = 48000, *,
                 decoder: CueDecoder | None = None, chunk_seconds: float = 30.0,
                 max_workers: int | None = None, stem_cache_dir: Path | None = None,
                 pocket_eq: bool = True, export_stems_dir: Path | None = None) -> None:
        self.executable = ffmpeg
        self._pocket_eq = bool(pocket_eq)
        self.version = MIXER_VERSION if self._pocket_eq else f"{MIXER_VERSION}-noeq"
        self._rate = rate
        self._decoder = decoder or StandardCueDecoder(ffmpeg)
        self._chunk_seconds = max(10.0, float(chunk_seconds))
        self._workers = max_workers or min(4, os.cpu_count() or 2)
        self._stem_cache_dir = Path(stem_cache_dir) if stem_cache_dir is not None else None
        self._export_stems_dir = Path(export_stems_dir) if export_stems_dir is not None else None
        self._ffmpeg_mixer = FfmpegSoundMixer(ffmpeg, rate)

    def _partition(self, cues: Sequence[SoundCue]) -> dict[str, list[SoundCue]]:
        return {
            "voice": [c for c in cues if c.kind == "voice"],
            "bgm": [c for c in cues if c.kind == "bgm"],
            "other": [c for c in cues if c.kind not in ("voice", "bgm")],
        }

    def _write_stem(self, name: str, cues: Sequence[SoundCue], seconds: float, path: Path,
                    on_progress: ProgressCallback | None, done_ref: list[float], total_work: float) -> bool:
        import numpy as np
        if not cues:
            return False
        total_frames = round(seconds * self._rate)
        chunk_frames = round(self._chunk_seconds * self._rate)
        if total_frames <= 0:
            return False
        intervals = [(c, round(c.start * self._rate), round((c.start + self._decoder.probe_duration(c)) * self._rate)) for c in cues]
        with path.open("wb") as fh:
            for f0 in range(0, total_frames, chunk_frames):
                f1 = min(total_frames, f0 + chunk_frames)
                buf = np.zeros((f1 - f0, 2), dtype=np.float32)
                active = [c for c, s, e in intervals if e > f0 and s < f1]
                self._accumulate_chunk(active, f0, f1, buf)
                fh.write(buf.tobytes())
                done_ref[0] += (f1 - f0) / self._rate
                if on_progress is not None and total_work > 0:
                    on_progress(min(done_ref[0], total_work), total_work, f"stem {name} {f1 / self._rate:.0f}/{seconds:.0f} s")
        return True

    def _accumulate_chunk(self, active: list[SoundCue], f0: int, f1: int, buf) -> None:
        if not active:
            return
        def _load(cue: SoundCue):
            cs = round(cue.start * self._rate)
            off = max(0, f0 - cs)
            return cs + off, self._decoder.decode_window(cue, self._rate, off, f1 - cs)
        with concurrent.futures.ThreadPoolExecutor(max_workers=min(self._workers, len(active))) as pool:
            for dst_start, arr in pool.map(_load, active):
                if len(arr) == 0:
                    continue
                hi = min(f1, dst_start + len(arr))
                if hi > dst_start:
                    buf[dst_start - f0:hi - f0] += arr[:hi - dst_start]

    def _build_stems(self, cues: Sequence[SoundCue], seconds: float, work_dir: Path,
                     on_progress: ProgressCallback | None) -> dict[str, Path]:
        groups = self._partition(cues)
        active_groups = {k: v for k, v in groups.items() if v}
        total_work = max(1e-6, seconds * max(1, len(active_groups)))
        done_ref = [0.0]
        paths: dict[str, Path] = {}
        for name, group_cues in active_groups.items():
            target = (self._stem_cache_dir or work_dir) / f"{name}_stem.f32"
            sidecar = target.with_suffix(".f32.sha256")
            if self._stem_cache_dir is not None:
                self._stem_cache_dir.mkdir(parents=True, exist_ok=True)
                key = _stem_cache_key(group_cues, seconds, self._rate)
                try:
                    stored = sidecar.read_text(encoding="utf-8").strip() if sidecar.is_file() else ""
                except (OSError, UnicodeDecodeError):
                    stored = ""
                if target.is_file() and stored == key:
                    done_ref[0] += seconds
                    paths[name] = target
                    continue
                sidecar.unlink(missing_ok=True)
                if self._write_stem(name, group_cues, seconds, target, on_progress, done_ref, total_work):
                    sidecar.write_text(key + "\n", encoding="utf-8")
                    paths[name] = target
            elif self._write_stem(name, group_cues, seconds, target, on_progress, done_ref, total_work):
                paths[name] = target
        return paths

    @staticmethod
    def _tap(label: str, key: str, export_map: dict[str, Path], tag: str,
             parts: list[str], mix_labels: list[str]) -> None:
        if key in export_map:
            parts.append(f"{label}asplit=2[{tag}_m][{tag}_out]")
            mix_labels.append(f"[{tag}_m]")
        else:
            mix_labels.append(label)

    def _dme_filter_chain(self, idx_map: dict[str, int], include_voice: bool,
                          export_map: dict[str, Path]) -> tuple[list[str], list[str]]:
        parts: list[str] = []
        mix_labels = ["[0:a]"]
        has_voice = "voice" in idx_map
        use_eq = self._pocket_eq and has_voice
        if has_voice and "bgm" in idx_map:
            vi, bi = idx_map["voice"], idx_map["bgm"]
            if include_voice and "D" in export_map:
                parts.append(f"[{vi}:a]asplit=3[vc][vs][d_out]")
                mix_labels.append("[vc]")
            elif include_voice:
                parts.append(f"[{vi}:a]asplit=2[vc][vs]")
                mix_labels.append("[vc]")
            else:
                parts.append(f"[{vi}:a]anull[vs]")
            bgm_src = f"[{bi}:a]{POCKET_EQ_BGM}[bp];[bp]" if use_eq else f"[{bi}:a]"
            parts.append(f"{bgm_src}[vs]sidechaincompress=threshold=0.03:ratio=3:attack=25:release=400:makeup=1:detection=rms[bd]")
            self._tap("[bd]", "M", export_map, "m", parts, mix_labels)
        else:
            if has_voice and include_voice:
                self._tap(f"[{idx_map['voice']}:a]", "D", export_map, "d", parts, mix_labels)
            elif has_voice:
                parts.append(f"[{idx_map['voice']}:a]anullsink")
            if "bgm" in idx_map:
                self._tap(f"[{idx_map['bgm']}:a]", "M", export_map, "m", parts, mix_labels)
        if "other" in idx_map:
            ol = f"[{idx_map['other']}:a]"
            if use_eq:
                parts.append(f"{ol}{POCKET_EQ_SFX}[ep]")
                ol = "[ep]"
            self._tap(ol, "E", export_map, "e", parts, mix_labels)
        return parts, mix_labels

    def _export_targets(self, stems: dict[str, Path], include_voice: bool) -> dict[str, Path]:
        if self._export_stems_dir is None:
            return {}
        targets: dict[str, Path] = {}
        if include_voice and "voice" in stems:
            targets["D"] = self._export_stems_dir / "D_dialogue.wav"
        if "bgm" in stems:
            targets["M"] = self._export_stems_dir / "M_music_ducked.wav"
        if "other" in stems:
            targets["E"] = self._export_stems_dir / "E_effects.wav"
        return targets

    def _final_command(self, exe: str, stems: dict[str, Path], seconds: float, out: Path,
                       include_voice: bool, codec: str) -> list[str]:
        cmd = [*ffmpeg_base_args(exe, loglevel="error"), "-f", "lavfi", "-t", f"{seconds:.6f}",
               "-i", f"anullsrc=r={self._rate}:cl=stereo"]
        idx_map: dict[str, int] = {}
        for i, (name, path) in enumerate(stems.items(), 1):
            cmd += ["-f", "f32le", "-ar", str(self._rate), "-ac", "2", "-i", path.as_posix()]
            idx_map[name] = i
        export_map = self._export_targets(stems, include_voice)
        parts, mix_labels = self._dme_filter_chain(idx_map, include_voice, export_map)
        parts.append(f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:normalize=0:duration=first[m]")
        tail = ["-map", "[m]", "-t", f"{seconds:.6f}", "-c:a", codec, out.as_posix()]
        for key, spath in export_map.items():
            tag = key.lower()
            parts.append(f"[{tag}_out]apad=whole_dur={seconds:.6f}[{tag}_pad]")
            tail += ["-map", f"[{tag}_pad]", "-t", f"{seconds:.6f}", "-c:a", "pcm_s16le", spath.as_posix()]
        return cmd + ["-filter_complex", ";".join(parts)] + tail

    def _run_final(self, exe: str, stems: dict[str, Path], seconds: float, out_p: Path,
                   loudness: Loudness | None, include_voice: bool,
                   on_progress: ProgressCallback | None, on_warn: Callable[[str], None] | None) -> Path:
        if self._export_stems_dir is not None:
            self._export_stems_dir.mkdir(parents=True, exist_ok=True)
        if loudness is None:
            cmd = self._final_command(exe, stems, seconds, out_p, include_voice, "pcm_s16le")
            run = run_ffmpeg_with_progress(cmd, seconds, on_progress) if on_progress else subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
            if run.returncode != 0:
                out_p.unlink(missing_ok=True)
                raise MediaError("ffmpeg could not finish stem mix: " + run.stderr.strip(), file=str(out_p))
            return out_p
        raw_p = out_p.with_suffix(".raw_sum.wav")
        try:
            cmd = self._final_command(exe, stems, seconds, raw_p, include_voice, "pcm_f32le")
            run = run_ffmpeg_with_progress(cmd, seconds, on_progress) if on_progress else subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
            if run.returncode != 0:
                raise MediaError("ffmpeg could not finish stem sum: " + run.stderr.strip(), file=str(out_p))
            return self._ffmpeg_mixer.normalize_wav(exe, raw_p, out_p, loudness, self._rate, on_warn)
        finally:
            raw_p.unlink(missing_ok=True)

    def mix_ducked_background(self, cues: Sequence[SoundCue], seconds: float, out: Path) -> Path:
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg")
        with tempfile.TemporaryDirectory(prefix="vidkit-stems-") as tmp:
            stems = self._build_stems(cues, seconds, Path(tmp), None)
            return self._run_final(exe, stems, seconds, Path(out), None, False, None, None)

    def mix_with_progress(self, cues: Sequence[SoundCue], seconds: float, out: Path,
                          loudness: Loudness | None = None,
                          on_progress: ProgressCallback | None = None,
                          on_warn: Callable[[str], None] | None = None) -> Path:
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg")
        with tempfile.TemporaryDirectory(prefix="vidkit-stems-") as tmp:
            stems = self._build_stems(cues, seconds, Path(tmp), on_progress)
            return self._run_final(exe, stems, seconds, Path(out), loudness, True, on_progress, on_warn)

    def mix(self, cues: Sequence[SoundCue], seconds: float, out: Path,
            loudness: Loudness | None = None, reporter: Reporter | None = None) -> Path:
        on_prog = (lambda d, t, info: reporter.progress("audio mix", d, t, info)) if reporter is not None else None
        on_warn = reporter.warn if reporter is not None else None
        return self.mix_with_progress(cues, seconds, out, loudness, on_prog, on_warn)
