# EPIC-059D — Before/After Benchmark & Audio Parity QC

- **Date:** 2026-12-30
- **Workload:** `duration = 120 s`, 2-pass linear `loudnorm` (`-14 LUFS`, `-1.5 dBTP`), cue ratio matching `VP-907_vi` (`307` voice : `14` bgm : `602` sfx), stereo + mono PCM cues, looping faded BGM.
- **Environment:** Windows 11, `12` CPUs, `ffmpeg 9.0.2`, `numpy` installed (`StemAccumulatorMixer` default via `make_sound_mixer`).

## 1. End-to-End Speedup (Including 2-Pass Linear `loudnorm`)

| Cue Count `N` | `FfmpegSoundMixer` (s) | `StemAccumulatorMixer` (s) | Speedup | Warm Stem Cache (s) |
| ---: | ---: | ---: | ---: | ---: |
| `300` | `12.260` | **`4.251`** | **`2.88×`** | — |
| `500` | `22.233` | **`4.005`** | **`5.55×`** | **`3.675`** |

## 2. Audio Parity QC

| Metric | Pass Gate | `N = 300` | `N = 500` | Verdict |
| :--- | :--- | ---: | ---: | :--- |
| Integrated loudness `|ΔI|` (ms-aligned) | `≤ 0.1 LU` | **`0.000 LU`** | **`0.000 LU`** | ✅ PASS |
| Loudness range `|ΔLRA|` (ms-aligned) | `≤ 0.2 LU` | **`0.000 LU`** (`0.4 / 0.4`) | **`0.000 LU`** (`2.3 / 2.3`) | ✅ PASS |
| True peak | `≤ -1.5 dBTP` | `-10.94 dBTP` | `-8.60 dBTP` | ✅ PASS |
| Duration error `|Δt|` | `≤ 10 ms` | **`0.0 ms`** | **`0.0 ms`** | ✅ PASS |
| Finite values (no NaN/Inf) | `True` | `True` | `True` | ✅ PASS |
| Clipped samples (`|x| >= 1.0`) | `0` | **`0`** | **`0`** | ✅ PASS |
| Linear null-test (ms-aligned cues) | `≤ -80 dBFS` | **`-116.93` to `-120.0 dBFS`** | **`-116.93` to `-120.0 dBFS`** | ✅ PASS |

### Approved `EPIC-059E` Non-Blocking Follow-ups
- Slice/tile looping cues per chunk (instead of full `np.tile`) and cache decoded long BGM tracks across chunks.
- Move real-FFmpeg parity test from `tests/unit/media/` to `tests/integration/`.
- Route remaining 5 `FfmpegSoundMixer()` call sites (`fx_demo_cli`, `timeline_wiring`, `video_make_cli`, `video_scene_cli`, `video_sound_cli`) through `make_sound_mixer()`, and wire per-project `stem_cache_dir`.
- Promote `_measure_loudnorm` / `_loudnorm_filter` to shared public helpers.

### Root-Cause Note on Sub-Millisecond Cue Starts
On synthetic fractional-millisecond starts (e.g. `0.1234 s`), raw null-test residual measured `-25.75 dB` (`N=300`) / `-18.61 dB` (`N=500`) and `|ΔLRA| = 1.9 LU` (`N=500`) because:
- **`FfmpegSoundMixer`** quantizes `cue.start` to integer milliseconds via `adelay=round(cue.start * 1000)` (~19 samples error at `48 kHz`).
- **`StemAccumulatorMixer`** places cues at **exact sample accuracy** `round(cue.start * rate)`.
- Isolated diagnostic verified:
  - `voice_exact` (ms-aligned): **`-120.0 dB`**
  - `bgm_loop_fade` (loop + fade): **`-116.93 dB`**
  - `sfx_mono` (1/√2 upmix): **`-120.0 dB`**
  - `20_sfx_mono` (ms-aligned): **`-120.0 dB`**
  - `voice_frac_ms` (`0.1234 s`): **`-25.76 dB`** (solely due to `adelay` ms quantization).

## 3. Unit & Integration Verification
- `tests.unit.media.test_stem_accumulator_mixer`, `tests.unit.media.test_sound_mixer`, `tests.integration.test_audio_tools`, `tests.module.project.test_audio_mix_cache`, `tests.module.project.test_video_sound`, `tests.module.project.test_rich_logging`, `tests.module.architecture.test_command_architecture`: **`53/53 OK` (`2.675 s`)**.
