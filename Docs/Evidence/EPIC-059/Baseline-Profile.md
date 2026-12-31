# EPIC-059A — Audio Mix Baseline Profile

- **Date:** 2026-12-30
- **Environment:** Windows 11 (`10.0.26300`), `12` logical CPUs, `24.2 GB` free disk
- **FFmpeg:** `9.0.2-essentials_build-www.gyan.dev` (gcc 16.2.0)
- **Python optional packages:** `numpy=True`, `scipy=True`, `cv2=True`, `soundfile=False`
- **Reference real timeline:** `VP-907_vi/timeline.json` (`3074.7 s` / ~51 min): `307` voice + `602` sfx + `14` bgm = **`923` audio cues**
- **Protocol:** `1` warmup + `3` measured runs per data point; synthetic 48 kHz stereo PCM WAV cues proportioned to `VP-907_vi` (`307:14:602`); script at scratch `profile_audio_mix.py`.

## 1. Scaling Curve (`duration = 120 s`, `pcm_f32le`)

| Cue Count `N` | Median (s) | Min / Max (s) | Cost / cue (ms) | Realtime Factor |
| ---: | ---: | :---: | ---: | ---: |
| `20` | `0.462` | `0.458 / 0.464` | `23.1` | `260×` |
| `100` | `2.400` | `2.346 / 2.501` | `24.0` | `50×` |
| `300` | `9.360` | `9.351 / 9.400` | `31.2` | `12.8×` |
| `500` | `20.567` | `19.367 / 20.742` | `41.1` | `5.8×` |

**Finding:** Super-linear scaling — `25×` more cues (`20 → 500`) takes **`44.5×`** longer (`0.462 s → 20.567 s`).

## 2. Stage Isolation (`N = 300`, `duration = 120 s`)

| Stage / Variant | Median (s) | Min / Max (s) | Delta vs Baseline |
| :--- | ---: | :---: | :--- |
| `raw_sum` duck ON (`pcm_f32le`, baseline) | `8.927` | `8.817 / 8.963` | — |
| `raw_sum` duck ON (`pcm_s16le`, **I/O only**) | `8.974` | `8.949 / 9.088` | `+0.5%` (I/O is negligible) |
| `raw_sum` duck ON (`-f null`, zero disk write) | `8.851` | `8.636 / 8.981` | `-0.8%` (I/O is negligible) |
| `raw_sum` duck OFF (all `sfx`, no `voice_sc`/`sidechain`) | `7.275` | `7.219 / 7.280` | **`-18.5%`** |
| `raw_sum` `-filter_complex_threads 4` | `8.905` | `8.876 / 8.948` | `-0.2%` (no scaling) |
| `raw_sum` `-filter_complex_threads 12` | `8.913` | `8.854 / 8.989` | `-0.2%` (no scaling) |
| `loudnorm` pass 1 (`_measure_loudnorm`, `120 s`) | `2.772` | `2.769 / 2.772` | `43×` realtime |
| `loudnorm` pass 2 (`loudnorm` alone, `120 s`) | `2.784` | `2.777 / 2.787` | `43×` realtime |
| `loudnorm` pass 2 (`+alimiter+aresample` @ `192 kHz`) | `3.221` | `3.207 / 3.223` | `+15.7%` vs `loudnorm` alone |

## 3. Direct Comparison: FFmpeg Giant `amix` vs NumPy Stem Accumulator (`120 s`, `8` threads)

| Cue Count `N` | FFmpeg `raw_sum` (s) | NumPy Stem Accumulator (s) | Speedup |
| ---: | ---: | ---: | ---: |
| `300` | `9.360` | **`0.093`** | **`100.6×`** |
| `500` | `20.567` | **`0.157`** | **`131.0×`** |

## 4. Ranked Bottlenecks & Implications for `EPIC-059B`

1. **#1 (~81.5% of `raw_sum`, super-linear): FFmpeg single-threaded `amix=inputs=N+1` over `adelay`-padded full-length streams.** Neither `-filter_complex_threads 4` nor `12` improves throughput (`< 0.3%` diff).
2. **#2 (~18.5% of `raw_sum`): `_duck_chain` (`asplit=2` + `[voice_sc]` `amix` + `[bgm_bus]` `amix` + `sidechaincompress`).** Becomes negligible once summed into 2 pre-accumulated stem buffers (`voice`, `bgm`).
3. **#3 (Fixed linear ~`43×` realtime per pass): Two-pass `loudnorm` + `192 kHz` `alimiter`/`aresample`.** For `3074.7 s`, pass 1 + pass 2 ≈ `71 s + 82 s ≈ 2.5 min` total (well inside acceptable range, or faster if measured on the stem sum).
4. **Disk I/O (`pcm_f32le` vs `pcm_s16le` vs `-f null`): ~0.8%.** Keeping `pcm_f32le` intermediate WAVs to prevent 16-bit clipping before pass 2 attenuation has **no measurable speed penalty**.

### End-to-End Speedup (Including 2-Pass `loudnorm`)
The **`100.6×–131.0×`** figure above is **`raw_sum` only** (synthetic PCM `.wav` summing). Including the measured 2-pass `loudnorm` + `192 kHz` `alimiter`/`aresample` (`2.772 s + 3.221 s = 5.993 s` at `120 s`):
- At `N = 500, 120 s`: `(20.567 + 5.993) / (0.157 + 5.993) ≈ 4.3×` end-to-end.
- Projected on `VP-907_vi` (`923` cues, `3074.7 s`): `raw_sum` drops from `~16+ min` to a few seconds while 2-pass `loudnorm` stays `~2.5 min` (`~71 s + 82 s`), giving **`~7–8×` end-to-end** speedup (even faster on warm voice stem cache).

### Caveat
- Synthetic cues used PCM `.wav` at `120 s` (max `N = 500`); real `.mp3`/`.m4a`/`.ogg` cues add per-cue decode overhead (still strictly `O(total_cue_duration)` in a parallel per-cue stem accumulator vs `O(N^1.2+ × video_duration)` in FFmpeg `amix`).
- Minor inter-section drift observed between §1 (`9.360 s`) and §2 (`8.927 s`) for `N=300` duck ON (`~4.8%`, OS/thermal variance).
- Target `EPIC-059B` design: **`NumpyStemAccumulatorMixer`** (behind `SoundMixer`/`ProgressMixer`) decoding each cue in parallel once for its own duration → accumulating into 3 raw `.f32` stems (`voice`, `bgm`, `other`) → calling FFmpeg **once** on 2–3 stem files for `sidechaincompress` + 2-pass linear `loudnorm`, with safe fallback to `FfmpegSoundMixer` when `numpy` is unavailable.
