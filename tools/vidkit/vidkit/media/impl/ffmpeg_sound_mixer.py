"""Mixes sound cues with ffmpeg."""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from collections.abc import Callable, Sequence
from pathlib import Path

from vidkit.core import Loudness, Reporter, SoundCue, SoundMixer

from ..models.errors import MediaError, ToolNotFound
from .ffmpeg_progress import parse_out_time_us, run_ffmpeg_with_progress

__all__ = ["FfmpegSoundMixer", "parse_out_time_us"]


class FfmpegSoundMixer(SoundMixer):
    """One input per cue, each delayed to its start and set to its gain, summed without normalising (so a cue keeps the level it was given), padded with
    silence and cut to the length asked for (with a `Loudness`, normalized with two-pass linear `loudnorm` via a float intermediate WAV); written as 48 kHz stereo PCM.

    >>> cmd = FfmpegSoundMixer.command("ffmpeg", [SoundCue(Path("a.wav"), 1.0, -6.0)], 3.0, Path("o.wav"))
    >>> (cmd[0], "adelay=1000|1000" in cmd[cmd.index("-filter_complex") + 1])
    ('ffmpeg', True)
    """

    def __init__(self, ffmpeg: str = "ffmpeg", rate: int = 48000) -> None:
        self.executable, self._rate = ffmpeg, rate

    @staticmethod
    def _cue_chain(cues: Sequence[SoundCue], rate: int, duck: bool) -> tuple[list[str], list[str]]:
        inputs, parts = [], []
        for k, cue in enumerate(cues, 1):
            inputs += ["-i", cue.path.as_posix()]
            ms = round(cue.start * 1000)
            loop = "aloop=loop=-1:size=2147483647," if cue.loop else ""
            cut = f"atrim=start={cue.clip[0]:.6f}:end={cue.clip[1]:.6f},asetpts=PTS-STARTPTS," if cue.clip else ""
            tempo = f"atempo={cue.speed:g}," if cue.speed != 1.0 else ""
            fit = FfmpegSoundMixer.fit(cue)
            label = f"v{k}" if duck and cue.kind == "voice" else f"b{k}" if duck and cue.kind == "bgm" else f"c{k}"
            parts.append(f"[{k}:a]aformat=sample_rates={rate}:channel_layouts=stereo,{cut}{tempo}{loop}{fit}volume={cue.gain_db:g}dB,adelay={ms}|{ms}[{label}]")
        return inputs, parts

    @staticmethod
    def _duck_chain(voice_ks: list[int], bgm_ks: list[int], seconds: float, sidechain: tuple[float, float, int, int]) -> list[str]:
        parts = [f"[v{k}]asplit=2[c{k}][control{k}]" for k in voice_ks]
        voices = "".join(f"[control{k}]" for k in voice_ks)
        parts.append(f"{voices}amix=inputs={len(voice_ks)}:normalize=0:duration=longest,"
                     f"apad=whole_dur={seconds:.6f}[voice_sc]")
        if len(bgm_ks) == 1:
            bgm_src = f"[b{bgm_ks[0]}]"
        else:
            bgms = "".join(f"[b{k}]" for k in bgm_ks)
            parts.append(f"{bgms}amix=inputs={len(bgm_ks)}:normalize=0:duration=longest,"
                         f"apad=whole_dur={seconds:.6f}[bgm_bus]")
            bgm_src = "[bgm_bus]"
        thr, ratio, attack, release = sidechain
        parts.append(f"{bgm_src}[voice_sc]sidechaincompress=threshold={thr:g}:ratio={ratio:g}:attack={attack}:release={release}:makeup=1:detection=rms[bgm_duck]")
        return parts

    @staticmethod
    def _loudnorm_filter(loudness: Loudness, rate: int, measured: dict | None = None) -> str:
        ceiling_db = min(loudness.true_peak_db, -1.5)
        limit = 10.0 ** (ceiling_db / 20.0)
        ln = f"loudnorm=I={loudness.lufs:g}:TP={ceiling_db:g}:LRA=11"
        if measured:
            ln += (f":measured_I={measured['input_i']}:measured_TP={measured['input_tp']}"
                   f":measured_LRA={measured['input_lra']}:measured_thresh={measured['input_thresh']}"
                   f":offset={measured['target_offset']}:linear=true")
        # Run alimiter before downsampling (192 kHz oversampled) to cap inter-sample true peak.
        return f"{ln},alimiter=limit={limit:.4f}:level=disabled,aresample={rate}"

    @staticmethod
    def _loudnorm_chain(loudness: Loudness, rate: int, measured: dict | None = None) -> str:
        return f"[x]{FfmpegSoundMixer._loudnorm_filter(loudness, rate, measured)}[m]"

    @staticmethod
    def command(exe: str, cues: Sequence[SoundCue], seconds: float, out: Path, rate: int = 48000, loudness: Loudness | None = None, include_voice: bool = True, sidechain: tuple[float, float, int, int] = (0.03, 3.0, 25, 400), measured: dict | None = None, codec: str = "pcm_s16le") -> list[str]:
        """The ffmpeg argument list (pure; paths are written with `/`)."""
        voice_ks = [k for k, c in enumerate(cues, 1) if c.kind == "voice"]
        bgm_ks = [k for k, c in enumerate(cues, 1) if c.kind == "bgm"]
        duck = bool(voice_ks) and bool(bgm_ks)
        inputs, parts = FfmpegSoundMixer._cue_chain(cues, rate, duck)
        cmd = [exe, "-y", "-loglevel", "error", "-f", "lavfi", "-t", f"{seconds:.6f}", "-i", f"anullsrc=r={rate}:cl=stereo"] + inputs
        if duck:
            parts.extend(FfmpegSoundMixer._duck_chain(voice_ks, bgm_ks, seconds, sidechain))
        output_ks = [k for k, cue in enumerate(cues, 1) if (include_voice or cue.kind != "voice") and not (duck and cue.kind == "bgm")]
        if not include_voice:
            parts.extend(f"[c{k}]anullsink" for k in voice_ks)
        duck_label = "[bgm_duck]" if duck else ""
        labels = "[0:a]" + "".join(f"[c{k}]" for k in output_ks) + duck_label
        total_inputs = len(output_ks) + 1 + int(duck)
        parts.append(f"{labels}amix=inputs={total_inputs}:normalize=0:duration=first" + ("[m]" if loudness is None else "[x]"))
        if loudness is not None:
            parts.append(FfmpegSoundMixer._loudnorm_chain(loudness, rate, measured))
        return cmd + ["-filter_complex", ";".join(parts), "-map", "[m]", "-t", f"{seconds:.6f}", "-c:a", codec, out.as_posix()]

    def mix_ducked_background(self, cues: Sequence[SoundCue], seconds: float, out: Path) -> Path:
        """Render the post-duck background while keeping voice as a control signal."""
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg")
        cmd = self.command(exe, cues, seconds, Path(out), self._rate, include_voice=False)
        run = self._run_cmd(cmd, Path(out))
        if run.returncode != 0:
            Path(out).unlink(missing_ok=True)
            raise MediaError("ffmpeg could not mix the background: " + run.stderr.strip(), file=str(out))
        return Path(out)

    @staticmethod
    def fit(cue: SoundCue) -> str:
        """The filters that cut a cue to `seconds` and fade it in and out (empty when it plays to its end)."""
        if cue.seconds is None:
            return ""
        t = lambda x: f"{x:.3f}".rstrip("0").rstrip(".") or "0"          # milliseconds, never an exponent
        out = f"atrim=duration={t(cue.seconds)},asetpts=PTS-STARTPTS,"
        out += f"afade=t=in:st=0:d={t(cue.fade_in)}," if cue.fade_in > 0 else ""
        return out + (f"afade=t=out:st={t(cue.seconds - cue.fade_out)}:d={t(cue.fade_out)}," if cue.fade_out > 0 else "")

    @staticmethod
    def _run_cmd(cmd: list[str], out: Path, seconds: float = 0.0,
                 on_progress: Callable[[float, float, str], None] | None = None) -> subprocess.CompletedProcess[str]:
        cwd, script = None, None
        run_cmd = cmd
        if sum(len(a) + 1 for a in cmd) > 24000 and "-filter_complex" in cmd:
            idx, script = cmd.index("-filter_complex"), out.with_suffix(".fc")
            script.write_text(cmd[idx + 1], encoding="utf-8")
            head = list(cmd[:idx])
            i_idxs = [i + 1 for i in range(len(head) - 1) if head[i] == "-i" and not head[i + 1].startswith("anullsrc=")]
            resolved = [Path(head[i]).resolve() for i in i_idxs]
            if resolved:
                common = Path(os.path.commonpath([str(p.parent) for p in resolved]))
                for j, rp in zip(i_idxs, resolved):
                    head[j] = Path(os.path.relpath(rp, common)).as_posix()
                cwd = str(common)
            tail = list(cmd[idx + 2:])
            if tail:
                tail[-1] = out.resolve().as_posix()
            run_cmd = head + ["-/filter_complex", script.resolve().as_posix()] + tail
        try:
            if on_progress is not None and seconds > 0:
                return run_ffmpeg_with_progress(run_cmd, seconds, on_progress, cwd=cwd)
            return subprocess.run(run_cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        finally:
            if script is not None:
                script.unlink(missing_ok=True)

    @staticmethod
    def _measure_loudnorm(exe: str, wav: Path, loudness: Loudness) -> dict | None:
        """Pass 1 of two-pass linear loudnorm: measure integrated LUFS/TP/LRA of `wav`."""
        ceiling_db = min(loudness.true_peak_db, -1.5)
        af = f"loudnorm=I={loudness.lufs:g}:TP={ceiling_db:g}:LRA=11:print_format=json"
        r = subprocess.run([exe, "-y", "-hide_banner", "-i", wav.as_posix(), "-af", af, "-f", "null", "-"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            return None
        m = re.search(r"\{\s*\"input_i\".*?\}", r.stderr, re.S)
        if not m:
            return None
        try:
            data = json.loads(m.group(0))
        except ValueError:
            return None
        if str(data.get("input_i", "-inf")).lower() in ("-inf", "inf", "nan"):
            return None
        return data

    def mix_with_progress(self, cues: Sequence[SoundCue], seconds: float, out: Path,
                          loudness: Loudness | None = None,
                          on_progress: Callable[[float, float, str], None] | None = None) -> Path:
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg and make sure `ffmpeg` runs in a terminal")
        out_p = Path(out)
        if loudness is None:
            run = self._run_cmd(self.command(exe, cues, seconds, out_p, self._rate, None), out_p, seconds, on_progress)
            if run.returncode != 0:
                out_p.unlink(missing_ok=True)
                raise MediaError("ffmpeg could not mix the sounds: " + run.stderr.strip(), file=str(out_p), fix="check that every sound file exists and opens")
            return out_p
        # Two-pass linear loudnorm via a 32-bit float intermediate WAV so peaks > 0 dBFS never hard-clip before attenuation.
        raw_p = out_p.with_suffix(".raw_sum.wav")
        try:
            run = self._run_cmd(self.command(exe, cues, seconds, raw_p, self._rate, None, codec="pcm_f32le"), raw_p, seconds, on_progress)
            if run.returncode != 0:
                raise MediaError("ffmpeg could not mix the sounds: " + run.stderr.strip(), file=str(out_p), fix="check that every sound file exists and opens")
            measured = self._measure_loudnorm(exe, raw_p, loudness)
            ln = self._loudnorm_filter(loudness, self._rate, measured)
            run2 = subprocess.run([exe, "-y", "-loglevel", "error", "-i", raw_p.as_posix(), "-af", ln, "-c:a", "pcm_s16le", out_p.as_posix()],
                                  capture_output=True, text=True, encoding="utf-8", errors="replace")
            if run2.returncode != 0:
                out_p.unlink(missing_ok=True)
                raise MediaError("ffmpeg could not normalize the mix: " + run2.stderr.strip(), file=str(out_p))
            return out_p
        finally:
            raw_p.unlink(missing_ok=True)

    def mix(self, cues: Sequence[SoundCue], seconds: float, out: Path, loudness: Loudness | None = None, reporter: Reporter | None = None) -> Path:
        on_progress = (lambda d, t, info: reporter.progress("audio mix", d, t, info)) if reporter is not None else None
        return self.mix_with_progress(cues, seconds, out, loudness, on_progress)
