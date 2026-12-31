# EPIC-060D — Verification and bounded-memory test suite

**Status:** 🔵 Planned
**Task type:** Execution
**Reasoning demand:** Medium — real FFmpeg parity + `tracemalloc` memory assertions
**Readiness:** Blocked — depends on `EPIC-060C`
**Source:** Owner: *"epic có task bạn chạy test để kiểm chứng luôn nhé"* (2026-12-31).
**Risk:** 🟡 — FFmpeg compressed-format timing tolerance and Windows memory pressure.
**Size:** S — test additions + verification run.
**Epic:** [README.md](../README.md)
**Depends on:** [EPIC-060C](EPIC-060C_audio-streaming-redesign.md)

---

## 1. Context and problem
Verify `EPIC-060A/B/C` end-to-end with unit, parity, edge-case, and `tracemalloc` peak-memory tests proving bounded RAM for long cues (non-looping WAV, looping WAV, mono, overlapping/1-frame fades, negative `cue.start`, out-of-bounds windows, truncated WAV, and FFmpeg windowed decode).

## 2. Acceptance criteria
- [ ] 1. Unit tests cover: mono windowed WAV, overlapping fades, 1-frame fade, negative `cue.start`, window past EOF/before 0, truncated odd-byte WAV, and looping WAV modulo parity.
- [ ] 2. FFmpeg windowed decode parity test passes on a real generated cue (e.g. `speed != 1.0` or mismatched sample rate / MP3 if ffmpeg supports).
- [ ] 3. `tracemalloc` test proves peak Python allocation for decoding a chunk of a long looping WAV is strictly bounded (well under full-cue size).
- [ ] 4. All `vidkit` targeted tests pass (`test_stem_accumulator_mixer`, `test_epic056_depth_semantics`, `test_cinematic_depth`, `test_cinematic_camera`, `test_traceability`) and file/function line limits pass.

## 3. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1–4 | `$env:OPENBLAS_NUM_THREADS="1"; $env:PYTHONPATH="tools\vidkit"; python -m unittest tests.unit.media.test_stem_accumulator_mixer tests.module.project.test_epic056_depth_semantics tests.unit.fx.test_cinematic_depth tests.module.project.test_cinematic_camera tests.module.architecture.test_traceability` | All pass, `0` errors | Not done | Not done |

- **Independent review:** Pending `EPIC-060E`.
