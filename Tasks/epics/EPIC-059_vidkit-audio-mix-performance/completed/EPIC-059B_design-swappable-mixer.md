# EPIC-059B — Design Swappable Fast Mixer Backend

- **Task type:** Design
- **Reasoning demand:** High
- **Risk:** Medium
- **Size:** M
- **Readiness:** Done
- **Status:** ✅ Done (2026-12-30) — Evidence: [Mixer-Design.md](../../../../Docs/Evidence/EPIC-059/Mixer-Design.md)
- **Depends on:** `EPIC-059A`

## Goal
Design an extensible, swappable mixer architecture grounded in `EPIC-059A` numbers (e.g. `NumpyStemAccumulatorMixer`, chunked parallel FFmpeg mixer, and legacy `FfmpegSoundMixer` fallback behind `SoundMixer` / `ProgressMixer`), assuming future backend swaps and per-stem caching (`voice`, `bgm`, `other`).

## Design Requirements
- Preserve `SoundMixer` / `ProgressMixer` contracts so callers (`cached_mix`, `video-build`, `video-sound`) do not change.
- **Draft numeric parity targets** (to lock against `EPIC-059A` evidence):
  - Integrated loudness: `|ΔI| ≤ 0.1 LU` vs baseline
  - True peak: `≤ -1.5 dBTP`, zero clipped samples (`|x| >= 1.0`)
  - LRA: `|ΔLRA| ≤ 0.2 LU`
  - Linear sum null-test residual: `≤ -80 dBFS` float32 (separate from non-linear `sidechaincompress`/`loudnorm` end-to-end tolerance)
  - Ducking envelope: onset/release curve correlation and max dB deviation (`attack=25 ms`, `release=400 ms`)
- Explicitly handle `_measure_loudnorm(...) -> None` (warn instead of silently falling back from 2-pass linear to 1-pass dynamic `loudnorm`).
- Handle Windows `MAX_PATH` / multi-drive `os.path.commonpath` edge cases (`C:` vs `D:`).
- Specify fallback behavior when optional dependencies (e.g. `numpy`) are absent.
- Specify memory cap / streaming chunk size for 70–120 minute timelines (avoid OOM on 6–16 GB machines).
- Specify per-stem cache invalidation keys (changing BGM/SFX must not re-mix unchanged voice cues).
