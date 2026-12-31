# EPIC-059B — Swappable Fast Mixer Design (`StemAccumulatorMixer`)

- **Status:** Revised after independent review (2026-12-30) — awaiting owner approval before `EPIC-059C` implementation
- **Inputs:** [Baseline-Profile.md](Baseline-Profile.md) (`EPIC-059A` measurements)
- **Key finding driving this design:** FFmpeg `amix=inputs=N+1` over `adelay`-padded full-length streams accounts for **`~81.5%`** of `raw_sum` and scales super-linearly (`44.5×` slower for `25×` cues). NumPy stem accumulation cuts `raw_sum` by **`100.6×–131.0×`** (`0.157 s` vs `20.567 s` at `N = 500, 120 s`), giving **`~4.3×` end-to-end** at `N = 500, 120 s` and **`~7–8×` projected** on `VP-907_vi` (`923` cues, `3074.7 s`) once 2-pass `loudnorm` (`~2.5 min`) is included.

## 1. Architecture & Swappable Seams (SOLID)

```mermaid
flowchart LR
    Caller["cached_mix / video-build / video-sound"] --> Seam["SoundMixer / ProgressMixer"]
    Factory["project/impl/sound_mixer_wiring.py<br/>VIDKIT_MIXER=auto|stem|ffmpeg"] --> Fast["StemAccumulatorMixer<br/>(numpy + raw .f32 stems)"]
    Factory --> Legacy["FfmpegSoundMixer<br/>(fallback, no numpy)"]
    Fast --> Dec["CueDecoder (ABC)<br/>16-bit PCM wave fast-path / FFmpeg pipe"]
    Fast --> Cache["Per-stem SHA-256 cache<br/>voice / bgm / other (raw .f32)"]
    Fast --> Final["Single FFmpeg final pass<br/>sidechaincompress + 2-pass linear loudnorm"]
```

- **Composition root rule (`vidkit-code-rules.md` §2.2, §2.3):** Reading `VIDKIT_MIXER` and selecting the backend lives in **`vidkit/project/impl/sound_mixer_wiring.py`** (NOT inside `vidkit.media`, and NOT inside `video_build_cli.py`, which is `397 / 400` lines). Log any fallback (e.g., missing `numpy`) via `Reporter`.
- **Single-responsibility split (each file `<= 400` lines, function `<= 40` lines):**
  1. `vidkit/media/contracts/cue_decoder.py`: `CueDecoder` ABC — `decode(cue, rate) -> np.ndarray` (shape `[frames, 2]`, `float32`, stereo at `rate`).
  2. `vidkit/media/impl/cue_decoder.py`:
     - **Fast path (strictly narrow):** `format_tag == 1` (PCM) and `sampwidth == 2` (`int16`) at `48 kHz` without `speed != 1.0`, catching `wave.Error` (e.g. `WAVE_FORMAT_IEEE_FLOAT` tag `3`, `WAVE_FORMAT_EXTENSIBLE` tag `0xFFFE`) and falling back to FFmpeg pipe.
     - **Universal path:** `.mp3`/`.m4a`/`.ogg`, 24/32-bit/float WAV, non-`48 kHz`, mono/multichannel, or `speed != 1.0` → single-cue FFmpeg pipe (`-f f32le -ac 2 -ar 48000 pipe:1`).
     - **Exact filter order** matching `ffmpeg_sound_mixer.py:42`: `aformat -> atrim(clip, source time) -> atempo(speed) -> aloop -> atrim(seconds, post-speed time) -> afade(in/out) -> volume -> adelay`.
     - **No chunked `atempo`:** when `speed != 1.0`, decode the cue once so WSOLA overlap-add state never resets mid-cue.
  3. `vidkit/media/impl/stem_accumulator_mixer.py`: `StemAccumulatorMixer(SoundMixer)` implementing **`mix()`**, **`mix_with_progress()`**, **and `mix_ducked_background()`** (required by `video-sound --stems` / `--dialogue-qc`). Split helpers (`_accumulate_chunk`, `_write_stem`, `_final_pass`) so every function stays `<= 40` lines.
  4. `vidkit/media/impl/ffmpeg_sound_mixer.py`: retained as fallback **and** reused for the final 2–3 input `sidechaincompress` + 2-pass linear `loudnorm` pass.

## 2. Headerless Raw `.f32` Stems & Bounded Memory
Standard RIFF/WAV hits a **4 GiB limit** (`48 kHz` stereo `pcm_f32le` = `384 KB/s` → `~1.38 GB/h` → `3 h = 4.15 GB` overflows RIFF header!). Also stdlib `wave` cannot write `pcm_f32le`.
- **Format:** write headerless raw `float32` stereo files (`voice_stem.f32`, `bgm_stem.f32`, `other_stem.f32`), passed to FFmpeg with `-f f32le -ar 48000 -ac 2 -i <stem>.f32`. Zero 4 GiB limit, zero header patching!
- **Fixed window:** `chunk_seconds = 300.0` (5 min) → `115.2 MB` per stereo `float32` stem → **`~345 MB` peak buffer RAM** for any timeline length (10 min to 3+ hours).
- **Cue duration probing:** when `cue.seconds is None` and `cue.loop=False`, probe active duration once before chunk scheduling (cached by `(path, st_size, st_mtime_ns)`).

## 3. Per-Stem Cache & `audio_mix_cache.py` Alignment
- Valid `SoundCue.kind` values are `("", "voice", "bgm", "sfx")` (`core/models/sound.py:40`):
  - `voice_stem.f32` + `.sha256` (`kind == "voice"`)
  - `bgm_stem.f32` + `.sha256` (`kind == "bgm"`)
  - `other_stem.f32` + `.sha256` (`kind not in ("voice", "bgm")`)
- Every stem key hashes `(mixer_version, rate, round(seconds, 6), sorted_cue_entries)` where each cue entry includes `(path.as_posix(), st_size, st_mtime_ns, start, seconds, clip, speed, gain_db, loop, fade_in, fade_out, kind)` (explicit deterministic sort key, since `SoundCue` is not `order=True`).
- Update `audio_mix_key()` in `audio_mix_cache.py` to also include `(backend, mixer_version, rate)` so toggling `VIDKIT_MIXER=ffmpeg` ↔ `stem` never serves a stale mix from the other backend.
- Unlink stale `.sha256` sidecar **before** overwriting any stem.

## 4. Final Mastering Pass & Empty-Stem Handling
Call FFmpeg **once** on **at most 3 stem inputs** (plus `[0:a] anullsrc` anchor):
- Always include `[0:a] anullsrc=r=48000:cl=stereo` as the first input to `amix=...:duration=first` so output length is exact `seconds` even if all stems are empty.
- Skip `sidechaincompress` unless **both** `voice` and `bgm` stems are non-empty (exact parity with `ffmpeg_sound_mixer.py:84`).
- `mix_ducked_background()`: omit `voice_stem` from outer `amix`, feed it solely as sidechain control.
- Pass 2 runs exact 2-pass linear `loudnorm` + `alimiter`/`aresample 192 kHz` → final `pcm_s16le` `out.wav`.

## 5. Locked Numeric Parity Gates (for `EPIC-059C` / `059D`)
| Metric | Pass Gate |
| :--- | :--- |
| Integrated loudness | `|ΔI| ≤ 0.1 LU` vs `FfmpegSoundMixer` |
| True peak | `≤ -1.5 dBTP`, zero clipped samples (`|x| >= 1.0`) |
| LRA | `|ΔLRA| ≤ 0.2 LU` vs `FfmpegSoundMixer` |
| Linear sum null-test residual | `≤ -80 dBFS` RMS (float32, without duck/`loudnorm`) |
| Ducking envelope | Attack `25 ms`, release `400 ms` (identical FFmpeg filter on stems) |
| Format integrity | `|Δt| ≤ 10 ms`, `48000 Hz`, stereo, `pcm_s16le`, finite (no NaN/Inf) |
| Peak RAM (accumulation) | `≤ 512 MB` buffer footprint for any timeline length |
| Cleanup on error / `Ctrl+C` | Zero orphan temp files (`try/finally`) |

## 6. Edge Cases & Explicit Error Handling
1. **`_measure_loudnorm(...) -> None`:** add optional `on_warn: Callable[[str], None] | None = None` callback to `mix_with_progress()` so fallback from 2-pass linear to 1-pass dynamic `loudnorm` logs an explicit warning via `Reporter`.
2. **Windows multi-drive `commonpath` (`C:` vs `D:`):** guard `os.path.commonpath(...)` in `FfmpegSoundMixer._run_cmd` with `try ... except ValueError` and keep absolute paths when drives differ.
3. **Optional `numpy` missing:** `sound_mixer_wiring.make_sound_mixer()` catches `ImportError`, logs a warning via `Reporter`, and falls back to `FfmpegSoundMixer`.
4. **Looping cues (`cue.loop=True`):** tile in-memory for the active `[chunk_start, chunk_end]` slice only — never allocate an infinite loop buffer.
5. **Fade accuracy across chunk boundaries:** compute `fade_in` / `fade_out` ramp from the cue's global timeline position (`sample_idx_in_cue`), not the chunk edge.
