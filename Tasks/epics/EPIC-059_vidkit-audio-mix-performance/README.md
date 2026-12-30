# EPIC-059 — VidKit Audio Mix Performance (Measure-First)

- **Status:** ⏳ Planned (do NOT implement yet — measure carefully first)
- **Origin:** Owner request (2026-12-30): *"lập epic như ko làm, cái này phải dược do đạt kỹ"* after observing `audio mix` still running at `~3.1×` realtime (`87.4 → 143.7 s` in `18 s`, est. `~16.5 min` for `3074.7 s`) even after single-sidechain BGM bus merge (`d953b9f5`).
- **Decisions:** None yet (to be recorded after `EPIC-059A` measurements and `EPIC-059B` design).
- **Phases:** Charter skipped (problem and evidence captured from live build); Tracking written ([TRACKING.md](TRACKING.md)); Baseline measurement is `EPIC-059A`.

## Measurable Goals
| Metric | Today (2026-12-30) | Target When Done (to refine in `059B`) |
| :--- | :--- | :--- |
| `VP-907_vi` (`3074.7 s`) `audio mix` wall-clock | `~16.5 min` est. (`~3.1×` realtime) | `≤ 60 s` (cold mix) / `≤ 15 s` (warm voice stem) |
| Integrated loudness parity | Baseline `FfmpegSoundMixer` | `|ΔI| ≤ 0.1 LU` vs baseline |
| True peak ceiling | `≤ -1.5 dBTP` | `≤ -1.5 dBTP`, zero clipped samples |
| LRA parity | Baseline `FfmpegSoundMixer` | `|ΔLRA| ≤ 0.2 LU` vs baseline |
| Intermediate/cache cleanup on error | `.raw_sum.wav` deleted in `finally` | Zero orphan temp files on error or `Ctrl+C` |

## Child Tasks

| ID | Title | Type | Risk | Size | Readiness | Depends on | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [EPIC-059A](incomplete/EPIC-059A_baseline-profiling.md) | Measure & profile `audio mix` bottlenecks on real long timeline | Research | Low | S | Ready | — | ⏳ Pending |
| [EPIC-059B](incomplete/EPIC-059B_design-swappable-mixer.md) | Design swappable fast mixer backend & stem-cache seam | Design | Medium | M | Draft | `059A` | ⏳ Pending |
| [EPIC-059C](incomplete/EPIC-059C_implement-fast-mixer.md) | Implement approved fast mixer with fallback & parity tests | Execution | High | M | Draft | `059B` | ⏳ Pending |
| [EPIC-059D](incomplete/EPIC-059D_benchmark-and-parity-qc.md) | Before/after benchmark & audio parity QC (LUFS/TP/LRA/diff) | Execution | Medium | S | Draft | `059C` | ⏳ Pending |
| [EPIC-059E](incomplete/EPIC-059E_redesign-pattern-review.md) | Final independent redesign & pattern review | Review | Low | S | Draft | `059D` | ⏳ Pending |

## Phase Exit Criteria
- **Measure (`059A`):** `Docs/Evidence/EPIC-059/Baseline-Profile.md` published with median of 3 runs, ranked bottleneck %, and scaling curve.
- **Design (`059B`):** Architecture, parity tolerances, RAM cap, and stem-cache keys approved by owner.
- **Build & Verify (`059C–059D`):** Unit/integration tests green, before/after table & parity QC published in `Docs/Evidence/EPIC-059/Results.md`.
- **Review (`059E`):** Independent reviewer verdict `Keep` (or follow-up findings resolved).

## Out of Scope
- Do NOT change any `tools/vidkit/` audio mixing code until `EPIC-059A` measurements and `EPIC-059B` design are approved.
- Do NOT alter `AMN-16` timeline files or voice takes.
