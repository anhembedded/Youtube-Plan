# EPIC-059A — Measure & Profile `audio mix` Bottlenecks

- **Task type:** Research
- **Reasoning demand:** Medium
- **Risk:** Low
- **Size:** S
- **Readiness:** Done
- **Status:** ✅ Done (2026-12-30) — Evidence: [Baseline-Profile.md](../../../../Docs/Evidence/EPIC-059/Baseline-Profile.md)
- **Depends on:** None

## Required Inputs
- `tools/vidkit/vidkit/media/impl/ffmpeg_sound_mixer.py` (Authoritative — current `_cue_chain`, `_duck_chain`, `_loudnorm_filter`, `_run_cmd`, `_measure_loudnorm`, `mix_with_progress`)
- Target long timeline fixture (`~3074.7 s`, matching real cue count/duration mix) or synthetic equivalent

## Scope & Invariants
- **In-scope:** measurement scripts in scratch, profiling tables, scaling curves, bottleneck attribution.
- **Out-of-scope:** modifying any production `tools/vidkit/` code or `AMN-16` files.

## Measurements Required
1. **Cue breakdown:** count, total duration, codec mix (`.wav` vs `.mp3`/`.m4a`/`.ogg`), source sample rate and channel count by `kind` (`voice`, `bgm`, `amb`, `sfx`).
2. **Stage-by-stage timing** (wall-clock, CPU %, peak RAM, bytes read/written):
   - Full `raw_sum` (`_cue_chain` + `_duck_chain` + outer `amix`), isolating:
     - `amix` #1: `[voice_sc]` (`asplit=2` + `amix` + `apad=whole_dur=...`)
     - `amix` #2: `[bgm_bus]` (when `len(bgm_ks) > 1` + `apad`)
     - `amix` #3: outer `amix=inputs=N+1`
     - `sidechaincompress` (duck on vs duck off)
     - per-cue filters (`aformat`, `atempo`, `aloop=loop=-1:size=2147483647`, `atrim`/`asetpts`/`afade`, `anullsrc`)
   - Output encoding overhead: `pcm_f32le` vs `pcm_s16le` vs `-f null` *(Note: `pcm_s16le` is measured **only** to isolate I/O bandwidth — never as a drop-in for `raw_sum.wav`, because peaks > 0 dBFS hard-clip before pass 2 attenuation).*
   - `loudnorm` pass 1 (`_measure_loudnorm`).
   - `loudnorm` pass 2: `loudnorm` alone vs `loudnorm + alimiter + aresample` (at internal **192 kHz**).
3. **Confounding controls:**
   - 1 warmup + 3 measured runs; report **median & spread** (cold vs warm OS page cache).
   - Record FFmpeg version/build, threading flags (`-threads`, `-filter_threads`, `-filter_complex_threads`), Windows `> 24000` char `-/filter_complex` `.fc` script path (`_run_cmd`), and disk type/free space (`~2.4 GB` raw `pcm_f32le` WAV at 51 min; `~5.5 GB` at 120 min).
4. **Scaling curve:** mix time vs cue count (`N = 20, 100, 300, 500`) to confirm `O(N × duration)` vs `O(total_cue_duration)`.
5. **Optional dependency probe:** check `numpy` / `scipy` / `soundfile` availability and measure single-cue decode throughput.

## Verification
- `Docs/Evidence/EPIC-059/Baseline-Profile.md` exists with exact commands, hardware/FFmpeg versions, repeat medians, and ranked bottleneck share (%).
